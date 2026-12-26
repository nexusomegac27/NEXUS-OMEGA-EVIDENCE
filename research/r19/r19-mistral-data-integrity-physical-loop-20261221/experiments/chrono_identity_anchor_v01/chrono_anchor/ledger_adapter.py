# -*- coding: utf-8 -*-
"""Append-only JSONL ledger for CHRONO_IDENTITY_ANCHOR v0.1.

Adapted from the CP48 ``curiosity_fw/fail_closed_adapter.py`` ledger
(FailClosedLedger): the local coordination primitives ``_atomic_write_bytes``
and ``_file_lock`` are adopted with unchanged semantics; the entry schema is
the chrono event schema.  Same fail-closed properties: locked append, atomic
same-filesystem replacement, strict chain parsing, duplicate-event-key
refusal, and a local (not independent) tail anchor whose mismatch is never
silently recertified.

Entry schema (exactly these five top-level fields):

    {"event_id", "parent_hash", "event_type", "ts", "payload"}

- ``ts`` is the atomic timestamp as a mapping (Timestamp fields);
- ``payload`` must contain the unique ``event_key`` (duplicate refusal);
- ``event_id`` is content-derived (``EVT-`` + 24 hex of the event content
  hash) and is re-verified on parse, so byte tampering fails closed;
- ``parent_hash`` is SHA-256 over the canonical JSON of the previous entry,
  ``GENESIS`` for the first entry.
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Dict, List, Mapping, Optional

from .atomic_clock import GENESIS_HASH, TIMESTAMP_FIELDS, Timestamp

CHRONO_LEDGER_VERSION = 1
CHRONO_EVENT_TYPES = frozenset({
    "ANCHOR_SET",
    "ANCHOR_RESOLVED",
    "ANCHOR_MISSED",
    "STATE_TRANSITION",
    "QUERY",
    "CLOSURE",
})
REQUIRED_FIELDS = ("event_id", "parent_hash", "event_type", "ts", "payload")


class ChronoLedgerError(RuntimeError):
    """Fail-closed ledger coordination or persistence error."""


def canonical_json(entry: Mapping[str, object]) -> str:
    return json.dumps(entry, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def entry_hash(entry: Mapping[str, object]) -> str:
    return hashlib.sha256(canonical_json(entry).encode("utf-8")).hexdigest()


def timestamp_mapping(mapping: object) -> Dict[str, object]:
    """Validate and normalize a timestamp mapping; raise on any anomaly."""
    if not isinstance(mapping, Mapping) or set(mapping) != set(TIMESTAMP_FIELDS):
        raise ChronoLedgerError("LEDGER_TS_FIELD_SET_INVALID")
    for name in ("monotonic_ns", "wall_clock_ms"):
        value = mapping[name]
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ChronoLedgerError("LEDGER_TS_NUMERIC_INVALID")
    for name in ("chain_hash", "signature"):
        value = mapping[name]
        if (not isinstance(value, str) or len(value) != 64 or
                any(c not in "0123456789abcdef" for c in value)):
            raise ChronoLedgerError("LEDGER_TS_HEX_INVALID")
    prev = mapping["prev_chain_hash"]
    if prev != GENESIS_HASH:
        if (not isinstance(prev, str) or len(prev) != 64 or
                any(c not in "0123456789abcdef" for c in prev)):
            raise ChronoLedgerError("LEDGER_TS_PREV_INVALID")
    if not isinstance(mapping["label"], str) or not mapping["label"].strip():
        raise ChronoLedgerError("LEDGER_TS_LABEL_INVALID")
    return {name: mapping[name] for name in TIMESTAMP_FIELDS}


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    """Atomic same-filesystem replacement (CP48 primitive); a failed write
    leaves the old bytes intact."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise


@contextmanager
def _file_lock(path: Path):
    """Local cross-process lock (CP48 primitive); stale locks fail closed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + 5.0
    fd: Optional[int] = None
    while True:
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode("ascii"))
            os.close(fd)
            fd = None
            break
        except FileExistsError:
            if time.monotonic() >= deadline:
                raise ChronoLedgerError("COORDINATION_LOCK_TIMEOUT")
            time.sleep(0.005)
        except Exception:
            if fd is not None:
                os.close(fd)
                fd = None
            try:
                path.unlink()
            except OSError:
                pass
            raise
    try:
        yield
    finally:
        try:
            path.unlink()
        except FileNotFoundError:
            pass


def _event_id(content: Mapping[str, object]) -> str:
    digest = hashlib.sha256(canonical_json(content).encode("utf-8")).hexdigest()
    return "EVT-" + digest[:24]


class ChronoLedger:
    """Locked, atomic JSONL append with a local (not independent) tail anchor."""

    def __init__(self, path) -> None:
        self.path = Path(path)
        self.tail_path = self.path.with_name(self.path.name + ".tail.json")
        self.lock_path = self.path.with_name(self.path.name + ".lock")

    # ------------------------------------------------------------------ parse
    def _parse(self, data: bytes) -> List[Dict[str, object]]:
        if not data:
            return []
        if not data.endswith(b"\n"):
            raise ChronoLedgerError("LEDGER_PARTIAL_LINE")
        entries: List[Dict[str, object]] = []
        previous: Optional[Dict[str, object]] = None
        event_keys = set()
        for line in data.decode("utf-8").splitlines():
            if not line.strip():
                raise ChronoLedgerError("LEDGER_EMPTY_LINE")
            try:
                entry = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ChronoLedgerError("LEDGER_JSON_INVALID") from exc
            if not isinstance(entry, dict) or set(entry) != set(REQUIRED_FIELDS):
                raise ChronoLedgerError("LEDGER_FIELD_SET_INVALID")
            if entry["event_type"] not in CHRONO_EVENT_TYPES:
                raise ChronoLedgerError("LEDGER_EVENT_TYPE_UNKNOWN")
            timestamp_mapping(entry["ts"])
            payload = entry["payload"]
            if (not isinstance(payload, dict) or "event_key" not in payload or
                    not isinstance(payload["event_key"], str) or
                    not payload["event_key"].strip()):
                raise ChronoLedgerError("LEDGER_EVENT_KEY_INVALID")
            if payload["event_key"] in event_keys:
                raise ChronoLedgerError("LEDGER_EVENT_KEY_REUSED")
            event_keys.add(payload["event_key"])
            content = {name: entry[name] for name in
                       ("event_type", "parent_hash", "ts", "payload")}
            if entry["event_id"] != _event_id(content):
                raise ChronoLedgerError("LEDGER_EVENT_ID_INVALID")
            if previous is None:
                if entry["parent_hash"] != GENESIS_HASH:
                    raise ChronoLedgerError("LEDGER_GENESIS_INVALID")
            elif entry["parent_hash"] != entry_hash(previous):
                raise ChronoLedgerError("LEDGER_PARENT_INVALID")
            previous = entry
            entries.append(entry)
        return entries

    def _check_tail(self, data: bytes) -> None:
        if not self.tail_path.exists():
            return
        try:
            anchor = json.loads(self.tail_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ChronoLedgerError("LEDGER_TAIL_ANCHOR_INVALID") from exc
        if (not isinstance(anchor, dict) or set(anchor) != {"bytes", "sha256"} or
                anchor["bytes"] != len(data) or
                anchor["sha256"] != hashlib.sha256(data).hexdigest()):
            raise ChronoLedgerError("LEDGER_TAIL_ANCHOR_MISMATCH")

    def _write_tail(self, data: bytes) -> None:
        anchor = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        _atomic_write_bytes(self.tail_path, (canonical_json(anchor) + "\n").encode("utf-8"))

    # ----------------------------------------------------------------- append
    def append(self, event_type: str, ts: object, payload: Mapping[str, object]) -> Dict[str, object]:
        """Append one event under lock; every anomaly fails closed."""
        if event_type not in CHRONO_EVENT_TYPES:
            raise ChronoLedgerError("LEDGER_EVENT_TYPE_UNKNOWN")
        ts_mapping = timestamp_mapping(ts._asdict() if isinstance(ts, Timestamp) else ts)
        if not isinstance(payload, Mapping):
            raise ChronoLedgerError("LEDGER_PAYLOAD_TYPE_INVALID")
        payload = dict(payload)
        event_key = payload.get("event_key")
        if (not isinstance(event_key, str) or not event_key.strip()):
            raise ChronoLedgerError("LEDGER_EVENT_KEY_MISSING")
        try:
            canonical_json({"ts": ts_mapping, "payload": payload})
        except (TypeError, ValueError) as exc:
            raise ChronoLedgerError("LEDGER_PAYLOAD_NOT_JSON_SERIALIZABLE") from exc
        with _file_lock(self.lock_path):
            data = self.path.read_bytes() if self.path.exists() else b""
            entries = self._parse(data)
            self._check_tail(data)
            if any(entry["payload"]["event_key"] == event_key for entry in entries):
                raise ChronoLedgerError("LEDGER_EVENT_KEY_REUSED")
            parent = GENESIS_HASH if not entries else entry_hash(entries[-1])
            content = {"event_type": event_type, "parent_hash": parent,
                       "ts": ts_mapping, "payload": payload}
            entry: Dict[str, object] = {
                "event_id": _event_id(content),
                "parent_hash": parent,
                "event_type": event_type,
                "ts": ts_mapping,
                "payload": payload,
            }
            new_data = data + (canonical_json(entry) + "\n").encode("utf-8")
            try:
                _atomic_write_bytes(self.path, new_data)
            except Exception as exc:
                raise ChronoLedgerError("LEDGER_APPEND_NOT_COMMITTED") from exc
            try:
                self._write_tail(new_data)
            except Exception as exc:
                # The ledger may already be committed.  The next append fails
                # closed on the old tail anchor; callers must quarantine.
                raise ChronoLedgerError("LEDGER_COMMITTED_TAIL_ANCHOR_FAILED") from exc
            return entry

    # ------------------------------------------------------------------ query
    def entries(self) -> List[Dict[str, object]]:
        data = self.path.read_bytes() if self.path.exists() else b""
        return self._parse(data)

    def count_events(self, event_type: Optional[str] = None) -> int:
        if event_type is None:
            return len(self.entries())
        return sum(1 for entry in self.entries() if entry["event_type"] == event_type)

    def last_link_hash(self) -> Optional[str]:
        data = self.path.read_bytes() if self.path.exists() else b""
        entries = self._parse(data)
        return entry_hash(entries[-1]) if entries else None

    def verify_chain(self) -> bool:
        try:
            data = self.path.read_bytes()
            entries = self._parse(data)
            self._check_tail(data)
            return bool(entries)
        except (OSError, ChronoLedgerError, UnicodeDecodeError):
            return False


__all__ = [
    "CHRONO_EVENT_TYPES",
    "CHRONO_LEDGER_VERSION",
    "ChronoLedger",
    "ChronoLedgerError",
    "REQUIRED_FIELDS",
    "canonical_json",
    "entry_hash",
    "timestamp_mapping",
]
