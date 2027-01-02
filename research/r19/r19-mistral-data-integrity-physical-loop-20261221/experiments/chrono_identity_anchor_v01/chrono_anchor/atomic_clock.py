# -*- coding: utf-8 -*-
"""Atomic Timestamp Generator for CHRONO_IDENTITY_ANCHOR v0.1.

Every timestamp is an unteilbares Tupel (NamedTuple, spec 4.4):

    ts = (monotonic_ns, wall_clock_ms, chain_hash, signature)

extended by two provenance fields (``prev_chain_hash``, ``label``) so that
``verify_ts(ts)`` can check signature *and* chain consistency in a fully
self-contained way, exactly as required by spec 4.4.

Chain and signature (spec 4.4):

    chain_hash = SHA256(prev_chain_hash || monotonic_ns || wall_clock_ms || label)
    signature  = HMAC-SHA256(genesis_key, chain_hash)

The ``||`` concatenation is implemented as a domain-separated, ``|``-joined
canonical byte string (documented deviation; see REPORT.md).

Token neutrality (M10): this module performs only deterministic hashing; it
contains no LLM call and no network I/O.
"""
from __future__ import annotations

import hashlib
import hmac
import time
from abc import ABC, abstractmethod
from typing import List, NamedTuple, Optional, Tuple

CHAIN_DOMAIN = "CHRONO-CIA-1"
GENESIS_HASH = "GENESIS"
TIMESTAMP_FIELDS = ("monotonic_ns", "wall_clock_ms", "chain_hash",
                    "signature", "prev_chain_hash", "label")


class AtomicClockError(RuntimeError):
    """Fail-closed clock error (invalid input, regression, unusable source)."""


def _valid_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


class Timestamp(NamedTuple):
    """Unteilbarer Zeitstempel: first four fields are the spec-4.4 tuple."""

    monotonic_ns: int
    wall_clock_ms: int
    chain_hash: str
    signature: str
    prev_chain_hash: str
    label: str


def chain_input(prev_chain_hash: str, monotonic_ns: int, wall_clock_ms: int,
                label: str) -> bytes:
    """Canonical, domain-separated chain input (unambiguous encoding)."""
    return b"|".join([
        CHAIN_DOMAIN.encode("ascii"),
        str(prev_chain_hash).encode("utf-8"),
        str(monotonic_ns).encode("ascii"),
        str(wall_clock_ms).encode("ascii"),
        str(label).encode("utf-8"),
    ])


class TimeSource(ABC):
    """Abstract deterministic time source; the clock never reads the wall directly."""

    @abstractmethod
    def monotonic_ns(self) -> int: ...

    @abstractmethod
    def wall_clock_ms(self) -> int: ...

    @abstractmethod
    def uncertainty_ms(self) -> int: ...


class SystemTimeSource(TimeSource):
    """Real system time.  Uncertainty is reported as 0 (honest boundary: no
    NTP/TSA anchoring is implemented; see REPORT.md GAP list)."""

    def monotonic_ns(self) -> int:
        return time.monotonic_ns()

    def wall_clock_ms(self) -> int:
        return int(time.time() * 1000)

    def uncertainty_ms(self) -> int:
        return 0


class ScriptedTimeSource(TimeSource):
    """Deterministic, explicitly driven time source for tests and fixtures.

    Refuses monotonic regressions (fail-closed); wall time may move freely in
    a scripted scenario.
    """

    def __init__(self, monotonic_ns: int = 0, wall_clock_ms: int = 0,
                 uncertainty_ms: int = 0) -> None:
        if not (_valid_int(monotonic_ns) and _valid_int(wall_clock_ms) and _valid_int(uncertainty_ms)):
            raise AtomicClockError("SCRIPTED_TIME_INVALID")
        self._mono = monotonic_ns
        self._wall = wall_clock_ms
        self._unc = uncertainty_ms

    def set(self, *, monotonic_ns: Optional[int] = None,
            wall_clock_ms: Optional[int] = None,
            uncertainty_ms: Optional[int] = None) -> None:
        if monotonic_ns is not None:
            if not _valid_int(monotonic_ns):
                raise AtomicClockError("MONOTONIC_INVALID")
            if monotonic_ns < self._mono:
                raise AtomicClockError("MONOTONIC_REGRESSION")
            self._mono = monotonic_ns
        if wall_clock_ms is not None:
            if not _valid_int(wall_clock_ms):
                raise AtomicClockError("WALL_CLOCK_INVALID")
            self._wall = wall_clock_ms
        if uncertainty_ms is not None:
            if not _valid_int(uncertainty_ms):
                raise AtomicClockError("UNCERTAINTY_INVALID")
            self._unc = uncertainty_ms

    def advance(self, wall_ms: int = 0, mono_ns: int = 0) -> None:
        if wall_ms:
            self.set(wall_clock_ms=self._wall + wall_ms)
        if mono_ns:
            self.set(monotonic_ns=self._mono + mono_ns)

    def monotonic_ns(self) -> int:
        return self._mono

    def wall_clock_ms(self) -> int:
        return self._wall

    def uncertainty_ms(self) -> int:
        return self._unc


class AtomicClock:
    """Hash-chained, HMAC-signed atomic timestamp generator (fail-closed)."""

    def __init__(self, genesis_key: bytes, time_source: TimeSource,
                 prev_chain_hash: str = GENESIS_HASH) -> None:
        if not isinstance(genesis_key, (bytes, bytearray)) or len(genesis_key) < 16:
            raise AtomicClockError("GENESIS_KEY_INVALID")
        if not isinstance(time_source, TimeSource):
            raise AtomicClockError("TIME_SOURCE_INVALID")
        self._genesis_key = bytes(genesis_key)
        self._time_source = time_source
        self._origin_prev = prev_chain_hash
        self._prev = prev_chain_hash
        self._stamps: List[Timestamp] = []

    @property
    def time_source(self) -> TimeSource:
        return self._time_source

    @property
    def last_chain_hash(self) -> str:
        return self._stamps[-1].chain_hash if self._stamps else self._prev

    def stamps(self) -> Tuple[Timestamp, ...]:
        return tuple(self._stamps)

    def stamp(self, label: str) -> Timestamp:
        """Emit the next atomic timestamp; refuses invalid labels/regressions."""
        if not isinstance(label, str) or not label.strip():
            raise AtomicClockError("LABEL_INVALID")
        mono = self._time_source.monotonic_ns()
        wall = self._time_source.wall_clock_ms()
        if not _valid_int(mono) or not _valid_int(wall):
            raise AtomicClockError("TIME_SOURCE_OUTPUT_INVALID")
        if self._stamps and mono < self._stamps[-1].monotonic_ns:
            raise AtomicClockError("MONOTONIC_REGRESSION")
        digest = hashlib.sha256(chain_input(self._prev, mono, wall, label)).hexdigest()
        signature = hmac.new(self._genesis_key, digest.encode("ascii"),
                             hashlib.sha256).hexdigest()
        ts = Timestamp(mono, wall, digest, signature, self._prev, label)
        self._prev = digest
        self._stamps.append(ts)
        return ts

    def verify_ts(self, ts: object, genesis_key: Optional[bytes] = None) -> str:
        """Self-contained verification: 'VALID' or 'INVALID' — never raises."""
        try:
            if not isinstance(ts, Timestamp):
                return "INVALID"
            expected = hashlib.sha256(
                chain_input(ts.prev_chain_hash, ts.monotonic_ns,
                            ts.wall_clock_ms, ts.label)
            ).hexdigest()
            if not hmac.compare_digest(expected, ts.chain_hash):
                return "INVALID"
            key = self._genesis_key if genesis_key is None else bytes(genesis_key)
            expected_sig = hmac.new(key, ts.chain_hash.encode("ascii"),
                                    hashlib.sha256).hexdigest()
            if not hmac.compare_digest(expected_sig, ts.signature):
                return "INVALID"
            if ts.chain_hash == ts.prev_chain_hash:
                return "INVALID"
            return "VALID"
        except Exception:
            return "INVALID"

    def verify_chain(self, stamps: Optional[List[Timestamp]] = None) -> bool:
        """Verify signature of every stamp and linkage prev -> chain_hash."""
        sequence = list(self._stamps if stamps is None else stamps)
        prev = self._origin_prev
        for ts in sequence:
            if self.verify_ts(ts) != "VALID":
                return False
            if ts.prev_chain_hash != prev:
                return False
            prev = ts.chain_hash
        return bool(sequence)


__all__ = [
    "AtomicClock",
    "AtomicClockError",
    "CHAIN_DOMAIN",
    "GENESIS_HASH",
    "ScriptedTimeSource",
    "SystemTimeSource",
    "TimeSource",
    "TIMESTAMP_FIELDS",
    "Timestamp",
    "chain_input",
]
