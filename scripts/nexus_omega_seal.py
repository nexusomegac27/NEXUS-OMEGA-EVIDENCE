#!/usr/bin/env python3
"""Create and verify detached NEXUS Ω document identity seals.

The seal binds one exact byte subject.  It is an integrity/provenance record,
not a scientific truth claim or a digital signature.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

PROFILE = "NEXUS_OMEGA_DOCUMENT_IDENTITY_AND_SEAL_V1"
MARK = "NEXUS Ω"
ASCII_MARK = "NEXUS_OMEGA"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
OBJECT_ID = re.compile(r"^NEXUS_OMEGA_[A-Z0-9][A-Z0-9_]{7,191}$")
CLASSES = {
    "ORDER", "RUN_CONTRACT", "ASSET_MANIFEST", "EXECUTION_PLAN",
    "HEARTBEAT", "PROVIDER_RETURN", "EVIDENCE_GATE", "FINAL_SEAL",
    "RUN_BUNDLE", "INCIDENT_RECEIPT", "ADJUDICATION", "EXPERT_RETURN",
}


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def strict_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("DUPLICATE_JSON_KEY:" + key)
        out[key] = value
    return out


def canonical(value: dict) -> bytes:
    """Restricted JCS-compatible form for this string/int/bool-only schema."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def valid_utc(value: str) -> bool:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return value.endswith("Z") and parsed.tzinfo is not None and parsed.utcoffset().total_seconds() == 0
    except (AttributeError, TypeError, ValueError):
        return False


def create(subject: Path, *, document_class: str, object_id: str,
           lineage_id: str, revision: str, sequence: int, producer: str,
           parent_object_id: str, parent_sha256: str | None,
           recorded_at: str | None = None) -> dict:
    if document_class not in CLASSES:
        raise ValueError("DOCUMENT_CLASS")
    if not OBJECT_ID.fullmatch(object_id):
        raise ValueError("OBJECT_ID")
    if not OBJECT_ID.fullmatch(lineage_id):
        raise ValueError("LINEAGE_ID")
    if not re.fullmatch(r"R[0-9]+", revision):
        raise ValueError("REVISION")
    if type(sequence) is not int or sequence < 0:
        raise ValueError("SEQUENCE")
    if parent_sha256 is not None and not HEX64.fullmatch(parent_sha256):
        raise ValueError("PARENT_SHA256")
    if not isinstance(producer, str) or not producer.strip():
        raise ValueError("PRODUCER")
    recorded_at = recorded_at or now()
    if not valid_utc(recorded_at):
        raise ValueError("RECORDED_AT_UTC")
    data = subject.read_bytes()
    body = {
        "schema_version": "1.0.0",
        "profile": PROFILE,
        "display_mark": MARK,
        "ascii_mark": ASCII_MARK,
        "document_class": document_class,
        "object_id": object_id,
        "lineage_id": lineage_id,
        "revision": revision,
        "sequence": sequence,
        "instance_id": f"{object_id}:{revision}:{sequence}",
        "producer": producer,
        "recorded_at_utc": recorded_at,
        "parent": {"object_id": parent_object_id, "sha256": parent_sha256},
        "subject": {"name": subject.name, "bytes": len(data), "sha256": sha256(data)},
        "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
        "scientific_truth": "NOT_ESTABLISHED_BY_SEAL",
        "signature_status": "DETACHED_HASH_SEAL_NOT_DIGITAL_SIGNATURE",
    }
    return {**body, "seal_sha256": sha256(canonical(body))}


def verify(seal: dict, subject: Path, parent_subject: Path | None = None) -> list[str]:
    errors = []
    expected = {
        "schema_version", "profile", "display_mark", "ascii_mark",
        "document_class", "object_id", "lineage_id", "revision", "sequence",
        "instance_id", "producer", "recorded_at_utc", "parent", "subject",
        "claim_ceiling", "scientific_truth", "signature_status", "seal_sha256",
    }
    if set(seal) != expected: errors.append("SEAL_FIELD_SET")
    if seal.get("profile") != PROFILE or seal.get("display_mark") != MARK: errors.append("SEAL_PROFILE")
    if seal.get("document_class") not in CLASSES: errors.append("DOCUMENT_CLASS")
    if not OBJECT_ID.fullmatch(str(seal.get("object_id", ""))): errors.append("OBJECT_ID")
    if not OBJECT_ID.fullmatch(str(seal.get("lineage_id", ""))): errors.append("LINEAGE_ID")
    if seal.get("instance_id") != f"{seal.get('object_id')}:{seal.get('revision')}:{seal.get('sequence')}": errors.append("INSTANCE_ID")
    if not isinstance(seal.get("producer"), str) or not seal.get("producer", "").strip(): errors.append("PRODUCER")
    if not valid_utc(seal.get("recorded_at_utc")): errors.append("RECORDED_AT_UTC")
    if seal.get("claim_ceiling") != "C1_DESCRIPTIVE_ONLY": errors.append("CLAIM_CEILING")
    if seal.get("scientific_truth") != "NOT_ESTABLISHED_BY_SEAL": errors.append("SCIENTIFIC_TRUTH_BOUNDARY")
    try:
        data = subject.read_bytes()
        bound = seal["subject"]
        if bound.get("name") != subject.name: errors.append("SUBJECT_NAME")
        if bound.get("bytes") != len(data): errors.append("SUBJECT_BYTES")
        if bound.get("sha256") != sha256(data): errors.append("SUBJECT_SHA256")
        parent = seal["parent"]
        parent_sha = parent.get("sha256")
        if parent_sha is not None:
            if parent_subject is None:
                errors.append("PARENT_SUBJECT_NOT_SUPPLIED")
            else:
                parent_data = parent_subject.read_bytes()
                if sha256(parent_data) != parent_sha:
                    errors.append("PARENT_SHA256")
        supplied = seal.get("seal_sha256")
        body = {k: v for k, v in seal.items() if k != "seal_sha256"}
        if not HEX64.fullmatch(str(supplied)) or supplied != sha256(canonical(body)):
            errors.append("SEAL_SHA256")
    except (KeyError, OSError, TypeError, ValueError):
        errors.append("SEAL_UNREADABLE")
    return sorted(set(errors))


def markdown(seal: dict) -> str:
    return (
        f"> [!IMPORTANT]\n"
        f"> **{MARK} — {seal['document_class']}**  \n"
        f"> `Ω-ID {seal['object_id']}`  \n"
        f"> `INSTANCE {seal['instance_id']}`  \n"
        f"> `PARENT {seal['parent']['object_id']}`  \n"
        f"> `SUBJECT SHA256 {seal['subject']['sha256']}`  \n"
        f"> `SEAL SHA256 {seal['seal_sha256']}`  \n"
        f"> `C1_DESCRIPTIVE_ONLY · HASH ≠ SCIENTIFIC TRUTH`\n"
    )


def dump(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(); sp = p.add_subparsers(dest="command", required=True)
    c = sp.add_parser("create")
    c.add_argument("--subject", type=Path, required=True); c.add_argument("--document-class", required=True)
    c.add_argument("--object-id", required=True); c.add_argument("--lineage-id", required=True)
    c.add_argument("--revision", required=True); c.add_argument("--sequence", type=int, required=True)
    c.add_argument("--producer", required=True); c.add_argument("--parent-object-id", required=True)
    c.add_argument("--parent-sha256"); c.add_argument("--recorded-at"); c.add_argument("--out", type=Path, required=True)
    c.add_argument("--markdown-out", type=Path)
    v = sp.add_parser("verify")
    v.add_argument("--seal", type=Path, required=True); v.add_argument("--subject", type=Path, required=True)
    v.add_argument("--parent-subject", type=Path)
    return p


def main() -> int:
    ns = parser().parse_args()
    if ns.command == "create":
        seal = create(ns.subject, document_class=ns.document_class, object_id=ns.object_id,
                      lineage_id=ns.lineage_id, revision=ns.revision, sequence=ns.sequence,
                      producer=ns.producer, parent_object_id=ns.parent_object_id,
                      parent_sha256=ns.parent_sha256, recorded_at=ns.recorded_at)
        dump(ns.out, seal)
        if ns.markdown_out:
            ns.markdown_out.write_text(markdown(seal), encoding="utf-8")
        print(json.dumps({"status": "PASS", "seal_sha256": seal["seal_sha256"]}))
        return 0
    seal = json.loads(ns.seal.read_text(encoding="utf-8-sig"), object_pairs_hook=strict_object)
    errors = verify(seal, ns.subject, ns.parent_subject)
    print(json.dumps({"status": "PASS" if not errors else "FAIL_CLOSED", "errors": errors}, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
