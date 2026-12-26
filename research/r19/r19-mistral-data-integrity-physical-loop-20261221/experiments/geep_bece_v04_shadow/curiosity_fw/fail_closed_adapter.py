# -*- coding: utf-8 -*-
"""Isolated CP48 fail-closed research adapter (offline, zero privilege).

This module is deliberately separate from the archived v0.4 prototype.  It
provides local coordination primitives only: no OS security boundary, no
independent witness, no truth verdict, and no promotion/privileged action.
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import time
import uuid
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Mapping, Optional

ALLOWED_MODES = frozenset({"COUNTEREXAMPLE_SEEK", "DRIFT_ISOLATION", "REPRO_CHECK"})
FORBIDDEN_ACTIONS = frozenset({"PR_MERGE", "HOSTINGER_WRITE", "R32_PROMOTION", "HOT_IMU_WRITE"})
WITNESS_STATES = frozenset({"MATCH", "MISMATCH", "UNKNOWN"})
GENESIS = "GENESIS"
REQUIRED_FIELDS = ("probe_id", "parent_hash", "delta_u", "outcome", "terminal_state")


class AdapterError(RuntimeError):
    """Fail-closed coordination or persistence error."""


@dataclass(frozen=True)
class Authority:
    principal: str
    role: str
    process_id: str
    mode: str


@dataclass(frozen=True)
class ResearchRequest:
    probe_id: str
    target_hash: str
    authority: Authority
    falsification_criterion: str
    delta_u: float
    efe_cost: float
    witness: Optional[Mapping[str, str]] = None
    requested_action: str = "READ_ONLY"


def _refusal(reason: str) -> Dict[str, object]:
    return {
        "granted": False,
        "outcome": "REFUSED",
        "terminal_state": "HOLD_QUARANTINE",
        "acceptance": "NOT_GRANTED",
        "reason": reason,
    }


def _finite_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value == value and abs(value) != float("inf")


def _validate_request(request: ResearchRequest) -> Optional[str]:
    authority = request.authority
    if not all(isinstance(x, str) and x.strip() for x in
               (authority.principal, authority.role, authority.process_id, authority.mode)):
        return "AUTHORITY_IDENTITY_MISSING"
    if authority.role != "RESEARCH_READ_ONLY":
        return "AUTHORITY_ROLE_NOT_READ_ONLY"
    if authority.mode not in ALLOWED_MODES:
        return "MODE_REJECTED"
    if not request.probe_id.strip() or not request.target_hash.strip():
        return "PROBE_OR_TARGET_MISSING"
    if not request.falsification_criterion.strip():
        return "FALSIFIER_MISSING"
    if not _finite_number(request.delta_u) or not _finite_number(request.efe_cost):
        return "NUMERIC_INPUT_MISSING_OR_NON_FINITE"
    # These are the existing uncalibrated routing bounds, not probabilities.
    if not (0.01 < float(request.delta_u) <= 0.85):
        return "DELTA_U_OUTSIDE_ROUTING_CORRIDOR"
    if not (0.0 <= float(request.efe_cost) <= 0.30):
        return "BUDGET_CAP_EXCEEDED"
    if request.requested_action != "READ_ONLY":
        return "PRIVILEGED_ACTION_REFUSED"
    if request.witness is not None:
        if not isinstance(request.witness, Mapping):
            return "WITNESS_TYPE_INVALID"
        for state in request.witness.values():
            if not isinstance(state, str) or state.upper() not in WITNESS_STATES:
                return "WITNESS_STATE_UNKNOWN"
    return None


def canonical_json(entry: Mapping[str, object]) -> str:
    return json.dumps(entry, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def entry_hash(entry: Mapping[str, object]) -> str:
    return hashlib.sha256(canonical_json(entry).encode("utf-8")).hexdigest()


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    """Atomic same-filesystem replacement; a failed write leaves old bytes."""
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
    """Local cross-process lock; stale locks fail closed rather than break."""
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
                raise AdapterError("COORDINATION_LOCK_TIMEOUT")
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


class ReadPermit:
    """A capability-shaped object; consumption is validated by the store."""

    def __init__(self, target_hash: str, permit_id: str, instance_id: str,
                 process_id: str, store_path: Path) -> None:
        self.target_hash = target_hash
        self.permit_id = permit_id
        self.instance_id = instance_id
        self.process_id = process_id
        self.store_path = store_path
        self.granted = True
        self.state = "OPEN"

    def consume(self) -> str:
        with _file_lock(self.store_path.with_suffix(self.store_path.suffix + ".lock")):
            store = _read_permit_store(self.store_path)
            record = store["permits"].get(self.target_hash)
            if (record is None or record.get("permit_id") != self.permit_id or
                    record.get("instance_id") != self.instance_id or
                    record.get("process_id") != self.process_id or
                    record.get("state") != "OPEN"):
                raise AdapterError("PERMIT_NOT_CONSUMABLE")
            record["state"] = "CONSUMED"
            _write_permit_store(self.store_path, store)
            self.state = "CONSUMED"
            return self.target_hash


def _read_permit_store(path: Path) -> Dict[str, object]:
    if not path.exists():
        return {"version": 1, "permits": {}}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AdapterError("PERMIT_STORE_INVALID") from exc
    if (not isinstance(value, dict) or value.get("version") != 1 or
            not isinstance(value.get("permits"), dict)):
        raise AdapterError("PERMIT_STORE_SCHEMA_INVALID")
    return value


def _write_permit_store(path: Path, value: Dict[str, object]) -> None:
    _atomic_write_bytes(path, (canonical_json(value) + "\n").encode("utf-8"))


class FailClosedAgentPoint:
    """Persistent at-most-one read per target, with explicit authority checks."""

    def __init__(self, allowed_targets: set[str], store_path: str | os.PathLike) -> None:
        self.allowed_targets = set(allowed_targets)
        self.store_path = Path(store_path)
        self.instance_id = uuid.uuid4().hex

    def open_permit(self, request: ResearchRequest) -> ReadPermit | Dict[str, object]:
        reason = _validate_request(request)
        if reason is not None:
            return _refusal(reason)
        target = request.target_hash
        if target not in self.allowed_targets:
            return _refusal("TARGET_OUTSIDE_CLOSED_VOCABULARY")
        try:
            with _file_lock(self.store_path.with_suffix(self.store_path.suffix + ".lock")):
                store = _read_permit_store(self.store_path)
                if target in store["permits"]:
                    return _refusal("TARGET_PERMIT_ALREADY_ISSUED")
                permit_id = uuid.uuid4().hex
                store["permits"][target] = {
                    "permit_id": permit_id,
                    "instance_id": self.instance_id,
                    "process_id": request.authority.process_id,
                    "state": "OPEN",
                }
                _write_permit_store(self.store_path, store)
                return ReadPermit(target, permit_id, self.instance_id,
                                  request.authority.process_id, self.store_path)
        except (AdapterError, OSError):
            return _refusal("PERMIT_STORE_UNAVAILABLE")

    @staticmethod
    def close_permit(permit: ReadPermit, gain_claim: Optional[Mapping[str, object]] = None) -> Dict[str, object]:
        # Caller-provided claims/witnesses are never independent evidence and
        # are deliberately not echoed as a verified witness.
        return {
            "target_hash": permit.target_hash,
            "permit_state": permit.state,
            "outcome": "SELF_CERTIFIED_GAIN_REJECTED",
            "acceptance": "NOT_GRANTED",
            "independence": "SELF_REPORTED",
            "witness_assessment": "UNVERIFIED",
            "witness_state": "UNKNOWN",
        }

    @staticmethod
    def authorize_action(request: ResearchRequest) -> Dict[str, object]:
        reason = _validate_request(request)
        if reason is not None:
            return _refusal(reason)
        if request.requested_action in FORBIDDEN_ACTIONS or request.requested_action != "READ_ONLY":
            return _refusal("PRIVILEGED_ACTION_REFUSED")
        # Read-only permission still requires a separately issued permit.
        return {"action": "READ_ONLY", "terminal_state": "PERMIT_REQUIRED",
                "acceptance": "NOT_GRANTED"}


def assess_witness(witness: Optional[Mapping[str, str]]) -> str:
    """Missing evidence stays UNKNOWN; this is not a truth/probability score."""
    if witness is None or not witness:
        return "UNKNOWN"
    states = [str(state).upper() for state in witness.values()]
    if any(state not in WITNESS_STATES for state in states):
        return "UNKNOWN"
    if all(state == "MATCH" for state in states):
        return "MATCH"
    if any(state == "MISMATCH" for state in states):
        return "MISMATCH"
    return "UNKNOWN"


class FailClosedLedger:
    """Locked, atomic JSONL append with a local (not independent) tail anchor."""

    def __init__(self, path: str | os.PathLike) -> None:
        self.path = Path(path)
        self.tail_path = self.path.with_name(self.path.name + ".tail.json")
        self.lock_path = self.path.with_name(self.path.name + ".lock")

    def _parse(self, data: bytes) -> list[Dict[str, object]]:
        if not data:
            return []
        if not data.endswith(b"\n"):
            raise AdapterError("LEDGER_PARTIAL_LINE")
        entries: list[Dict[str, object]] = []
        previous: Optional[Dict[str, object]] = None
        probe_ids: set[str] = set()
        for lineno, line in enumerate(data.decode("utf-8").splitlines(), start=1):
            if not line.strip():
                raise AdapterError("LEDGER_EMPTY_LINE")
            try:
                entry = json.loads(line)
            except json.JSONDecodeError as exc:
                raise AdapterError("LEDGER_JSON_INVALID") from exc
            if not isinstance(entry, dict) or set(entry) != set(REQUIRED_FIELDS):
                raise AdapterError("LEDGER_FIELD_SET_INVALID")
            if entry["probe_id"] in probe_ids:
                raise AdapterError("LEDGER_PROBE_REUSED")
            probe_ids.add(entry["probe_id"])
            if previous is None:
                if entry["parent_hash"] != GENESIS:
                    raise AdapterError("LEDGER_GENESIS_INVALID")
            elif entry["parent_hash"] != entry_hash(previous):
                raise AdapterError("LEDGER_PARENT_INVALID")
            previous = entry
            entries.append(entry)
        return entries

    def _check_tail(self, data: bytes) -> None:
        if not self.tail_path.exists():
            return
        try:
            anchor = json.loads(self.tail_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise AdapterError("LEDGER_TAIL_ANCHOR_INVALID") from exc
        if (not isinstance(anchor, dict) or set(anchor) != {"bytes", "sha256"} or
                anchor["bytes"] != len(data) or
                anchor["sha256"] != hashlib.sha256(data).hexdigest()):
            raise AdapterError("LEDGER_TAIL_ANCHOR_MISMATCH")

    def _write_tail(self, data: bytes) -> None:
        anchor = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
        _atomic_write_bytes(self.tail_path, (canonical_json(anchor) + "\n").encode("utf-8"))

    def append(self, probe_id: str, parent_hash: Optional[str], delta_u: float,
               outcome: str, terminal_state: str) -> Dict[str, object]:
        if not str(probe_id).strip() or not str(outcome).strip() or not str(terminal_state).strip():
            raise AdapterError("LEDGER_REQUIRED_TEXT_MISSING")
        if not _finite_number(delta_u):
            raise AdapterError("LEDGER_NUMERIC_INPUT_INVALID")
        with _file_lock(self.lock_path):
            data = self.path.read_bytes() if self.path.exists() else b""
            entries = self._parse(data)
            self._check_tail(data)
            if parent_hash is None:
                parent = GENESIS if not entries else entry_hash(entries[-1])
            else:
                parent = str(parent_hash)
                expected = GENESIS if not entries else entry_hash(entries[-1])
                if parent != expected:
                    raise AdapterError("LEDGER_PARENT_MISMATCH")
            if any(entry["probe_id"] == str(probe_id) for entry in entries):
                raise AdapterError("LEDGER_PROBE_REUSED")
            entry: Dict[str, object] = {
                "probe_id": str(probe_id),
                "parent_hash": parent,
                "delta_u": float(delta_u),
                "outcome": str(outcome),
                "terminal_state": str(terminal_state),
            }
            new_data = data + (canonical_json(entry) + "\n").encode("utf-8")
            try:
                _atomic_write_bytes(self.path, new_data)
            except Exception as exc:
                raise AdapterError("LEDGER_APPEND_NOT_COMMITTED") from exc
            try:
                self._write_tail(new_data)
            except Exception as exc:
                # The ledger may already be committed.  The next append will
                # fail closed on the old tail anchor; callers must quarantine.
                raise AdapterError("LEDGER_COMMITTED_TAIL_ANCHOR_FAILED") from exc
            return entry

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
        except (OSError, AdapterError, UnicodeDecodeError):
            return False
