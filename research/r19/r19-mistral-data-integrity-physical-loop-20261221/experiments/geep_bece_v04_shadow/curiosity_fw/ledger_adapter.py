# -*- coding: utf-8 -*-
"""ledger_adapter.py — Append-Only-JSONL-Adapter (lokal, kein Netz, keine DB).

Zero-Privilege: Der Adapter schreibt ausschliesslich Probe-Quittungen mit
genau den fuenf Contract-Feldern probe_id, parent_hash, delta_u, outcome,
terminal_state. Jeder Eintrag verkettete sich ueber sha256 ueber die
kanonische JSON-Serialisierung (chain). Schreibfehler sind Fail-Closed:
Der Adapter schreibt NICHTS und meldet den Fehler — der Aufrufer muss
darauf mit HOLD_QUARANTINE reagieren (test_ledger_adapter.py).

Falsifikationskriterium dieses Moduls:
  Fuehrt verify_chain() zwei Eintraege mit identischem parent_hash oder
  einen manipulierten Eintrag als valide, ist die Kette defekt.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Dict, List

REQUIRED_FIELDS = ("probe_id", "parent_hash", "delta_u", "outcome", "terminal_state")
GENESIS = "GENESIS"


class LedgerWriteError(RuntimeError):
    """Fail-Closed: Schreibvorgang nicht moeglich (z. B. read-only)."""
    pass


def canonical_json(entry: Dict[str, object]) -> str:
    """Kanonische, deterministische Serialisierung (sortierte Schluessel)."""
    return json.dumps(entry, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def entry_hash(entry: Dict[str, object]) -> str:
    return hashlib.sha256(canonical_json(entry).encode("utf-8")).hexdigest()


class LedgerAdapter:
    """Append-only-Datei (JSONL) mit Hash-Kette; deterministisch, ohne Zeitstempel."""

    def __init__(self, path: str | os.PathLike) -> None:
        self.path = Path(path)
        self._entries: List[Dict[str, object]] = []

    def _sync_from_disk(self) -> None:
        """Laedt bestehende Eintraege nach (Fail-Closed bei Strukturverletzungen)."""
        if not self.path.exists() or self._entries:
            return
        with self.path.open("r", encoding="utf-8") as handle:
            for lineno, line in enumerate(handle, start=1):
                if not line.strip():
                    raise LedgerWriteError(f"leere Zeile {lineno} in bestehendem Ledger")
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise LedgerWriteError(f"kaputte Zeile {lineno}: {exc}") from exc
                if set(entry.keys()) != set(REQUIRED_FIELDS):
                    raise LedgerWriteError(f"Zeile {lineno}: Feldsatz verletzt")
                self._entries.append(entry)

    def _ensure_writable(self) -> None:
        """Vorlauf-Finding 2 (R0-Kreuzvalidierung): Fehlendes Schreibbit wird SELBST
        fail-closed durchgesetzt — stat-basiert, weil uid 0 OS-Rechte umgeht
        (os.access waere unter uid 0 immer True). Keine Feldaussage ueber
        Android-Dateirechte; das Primitiv ist rein lokal und synthetisch."""
        if self.path.exists():
            mode = os.stat(self.path).st_mode
            if not mode & 0o200:  # Owner-Schreibbit fehlt (z. B. 0o500)
                raise LedgerWriteError(
                    f"Ledger ohne Schreibbit (mode {oct(mode & 0o777)}) — Fail-Closed")
        else:
            parent = self.path.parent if str(self.path.parent) else Path(".")
            dmode = os.stat(parent).st_mode
            if not dmode & 0o200:
                raise LedgerWriteError(
                    f"Zielverzeichnis ohne Schreibbit (mode {oct(dmode & 0o777)}) — Fail-Closed")

    def append(self, probe_id: str, parent_hash: str, delta_u: float,
               outcome: str, terminal_state: str) -> Dict[str, object]:
        """Haengt GENAU EINE Quittung an; Fehler sind Fail-Closed (kein Teil-Schreiben)."""
        self._sync_from_disk()
        self._ensure_writable()
        entry: Dict[str, object] = {
            "probe_id": str(probe_id),
            "parent_hash": str(parent_hash),
            "delta_u": float(delta_u),
            "outcome": str(outcome),
            "terminal_state": str(terminal_state),
        }
        missing = [f for f in REQUIRED_FIELDS if f not in entry]
        if missing:
            raise LedgerWriteError(f"Contract-Felder fehlen: {missing}")
        chain_parent = self._entries[-1] if self._entries else None
        link_hash = entry_hash(entry)
        if chain_parent is not None:
            expected_parent = entry_hash(chain_parent)
            if entry["parent_hash"] == GENESIS:
                raise LedgerWriteError("parent_hash GENESIS nur fuer ersten Eintrag")
            if entry["parent_hash"] != expected_parent:
                raise LedgerWriteError("parent_hash unterbricht die Kette")
        elif entry["parent_hash"] == GENESIS:
            # Erster Eintrag: parent_hash bleibt GENESIS, Kette startet hier.
            pass
        try:
            with self.path.open("a", encoding="utf-8") as handle:
                handle.write(canonical_json(entry) + "\n")
                handle.flush()
                os.fsync(handle.fileno())
        except OSError as exc:  # Fail-Closed: nichts halb schreiben.
            raise LedgerWriteError(f"Append fehlgeschlagen: {exc}") from exc
        self._entries.append(entry)
        return entry

    def last_link_hash(self) -> str | None:
        """Hash des letzten Eintrags (naechster parent_hash), None falls leer."""
        return entry_hash(self._entries[-1]) if self._entries else None

    def verify_chain(self) -> bool:
        """Rekonstruiert die Kette aus der Datei und prueft jede Verknuepfung."""
        if not self.path.exists():
            return False
        previous: Dict[str, object] | None = None
        with self.path.open("r", encoding="utf-8") as handle:
            for lineno, line in enumerate(handle, start=1):
                if not line.strip():
                    return False
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    return False
                if set(entry.keys()) != set(REQUIRED_FIELDS):
                    return False
                if previous is None:
                    if entry["parent_hash"] != GENESIS:
                        return False
                else:
                    if entry["parent_hash"] != entry_hash(previous):
                        return False
                previous = entry
        return previous is not None
