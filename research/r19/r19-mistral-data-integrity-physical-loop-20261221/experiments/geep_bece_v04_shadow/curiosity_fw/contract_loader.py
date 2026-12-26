# -*- coding: utf-8 -*-
"""contract_loader.py — Minimaler stdlib-Loader fuer gate_contract.yaml.

Bewusst ohne externe Abhängigkeiten (Auftrag: nur Standardbibliothek).
Unterstuetzt genau die Contract-Form: verschachtelte 2/4-Space-Maps,
Listen mit '- ' (Skalar oder Inline-JSON), Skalare (quoted str, float,
int, bool), '#'-Kommentare. Parse-Fehler sind Fail-Closed (Exception).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


class ContractSyntaxError(ValueError):
    """Fail-Closed: Contract nicht parsebar -> Loader verweigert."""


def _parse_scalar(raw: str) -> Any:
    text = raw.strip()
    if text.startswith('"') and text.endswith('"') and len(text) >= 2:
        return text[1:-1]
    if text.startswith("'") and text.endswith("'") and len(text) >= 2:
        return text[1:-1]
    if text in ("true", "True"):
        return True
    if text in ("false", "False"):
        return False
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        pass
    return text


def _parse_inline_value(text: str) -> Any:
    """'- [A, B]' Inline-Liste oder '- {..}' Inline-Map oder Skalar."""
    stripped = text.strip()
    if stripped.startswith("[") and stripped.endswith("]"):
        inner = stripped[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in inner.split(",")]
    if stripped.startswith("{") and stripped.endswith("}"):
        return json.loads(stripped.replace("'", '"'))
    return _parse_scalar(stripped)


def load_contract(path: str | Path) -> Dict[str, Any]:
    """Laedt das YAML-Gate-Contract ( eingeschraenktes Subset, fail-closed)."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    root: Dict[str, Any] = {}
    stack: List[tuple[int, Any]] = [(-1, root)]
    for lineno, raw in enumerate(lines, start=1):
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()
        while stack and indent <= stack[-1][0]:
            stack.pop()
        if not stack:
            raise ContractSyntaxError(f"Zeile {lineno}: Einrueckung ungueltig")
        parent = stack[-1][1]
        if stripped.startswith("- "):
            if not isinstance(parent, list):
                raise ContractSyntaxError(f"Zeile {lineno}: Listeneintrag ohne Liste")
            rest = stripped[2:].strip()
            # Fall 1: mehrschluesseliges Listen-Element ("- id: CT1" + Fortsetzung)
            if ":" in rest and not rest.startswith(("[", "{", '"', "'")):
                key, _, val = rest.partition(":")
                item_map: Dict[str, Any] = {}
                parent.append(item_map)
                stack.append((indent, item_map))
                if val.strip():
                    item_map[key.strip()] = _parse_inline_value(val)
                continue
            # Fall 2: Skalar- oder Inline-Listen-Element
            parent.append(_parse_inline_value(rest))
            continue
        if ":" not in stripped:
            raise ContractSyntaxError(f"Zeile {lineno}: kein Schluessel gefunden")
        key, _, value = stripped.partition(":")
        key = key.strip()
        value = value.strip()
        if value == "":
            nxt_stripped = ""
            for follow in lines[lineno:]:
                candidate = follow.split("#", 1)[0]
                if candidate.strip():
                    nxt_stripped = candidate.strip()
                    break
            child: Any = [] if nxt_stripped.startswith("- ") else {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = _parse_inline_value(value)
    return root


def validate_contract(contract: Dict[str, Any]) -> Dict[str, Any]:
    """Prueft Pflichtfelder des Gate-Contracts; fehlt eines -> Fail-Closed.

    Versionspolitik (dokumentiert, kein stiller Schema-Bruch):
      - "0.4": aktuelle Version (ADR-004_COMPAS_PRIOR); verlangt zwingend den
        Abschnitt epistemic_compass mit truth_claim_allowed=false und den vier
        Routing-Lanes sowie die Abwesenheit von fallback_on_unsupported.
      - "0.3": Vorlaeufer wird noch gelesen (Lesekompatibilitaet), aber ohne
        epistemic_compass-Anforderungen; fuer neue Laeufe nicht mehr vorgesehen.
    """
    gate = contract.get("curiosity_gate")
    if not isinstance(gate, dict):
        raise ContractSyntaxError("curiosity_gate fehlt")
    required = ["version", "claim_ceiling", "allowed_modes", "forbidden_actions",
                "trigger", "terminals", "ledger"]
    missing = [k for k in required if k not in gate]
    if missing:
        raise ContractSyntaxError(f"Pflichtfelder fehlen: {missing}")
    version = gate["version"]
    if version not in ("0.3", "0.4"):
        raise ContractSyntaxError("Contract-Version erwartet: 0.4 (Vorlaeufer 0.3 lesbar)")
    if not gate["ledger"].get("append_only"):
        raise ContractSyntaxError("ledger.append_only muss true sein (Fail-Closed)")
    fail_closed = gate.get("fail_closed")
    if isinstance(fail_closed, dict) and "fallback_on_unsupported" in fail_closed:
        raise ContractSyntaxError(
            "fallback_on_unsupported ist entfernt (Vorlauf-Finding 1) — Fail-Closed")
    if version == "0.4":
        compass = contract.get("epistemic_compass")
        if not isinstance(compass, dict):
            raise ContractSyntaxError("epistemic_compass fehlt (Pflicht ab v0.4)")
        if compass.get("mode") != "PRE_VALIDATION_PRIOR_ONLY":
            raise ContractSyntaxError("epistemic_compass.mode muss PRE_VALIDATION_PRIOR_ONLY sein")
        if compass.get("truth_claim_allowed") is not False:
            raise ContractSyntaxError("epistemic_compass.truth_claim_allowed muss false sein")
        lanes = compass.get("routing_lanes")
        expected = ["NOVEL_LOW_CITE_SANDBOX", "BASELINE_CORROBORATION",
                    "AUTHORITY_BIAS_CHECK", "QUARANTINE_UNVERIFIED"]
        if lanes != expected:
            raise ContractSyntaxError(f"routing_lanes erwartet: {expected}")
        anti = compass.get("anti_cementation")
        if not isinstance(anti, dict) or anti.get("weight_changes_require") != "versioned_adr_note":
            raise ContractSyntaxError("anti_cementation.weight_changes_require=versioned_adr_note fehlt")
        if not isinstance(anti.get("reserved_novelty_quota"), float) or \
                abs(anti["reserved_novelty_quota"] - 0.20) > 1e-9:
            raise ContractSyntaxError("anti_cementation.reserved_novelty_quota muss 0.20 sein")
    return gate
