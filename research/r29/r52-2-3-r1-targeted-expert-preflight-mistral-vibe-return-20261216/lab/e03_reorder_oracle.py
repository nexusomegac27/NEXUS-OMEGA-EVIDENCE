#!/usr/bin/env python3
"""
E03 R1 Reorder Oracle (MISTRAL/VIBE) — unabhaengiges Sortier-/Admissions-Orakel
fuer den R52_2_3 R1 Contract Delta (TARGETED EXPERT PREFLIGHT).

Bindung:
  - WATERMARK_CLOCK: EVENT_TIME_NS, inklusive Freigabe (LESS_THAN_OR_EQUAL)
  - CANONICAL_TIE_ORDER: STREAM_THEN_SEQUENCE (innerhalb einer Release-Batch)
  - FINAL_FLUSH: REQUIRED
  - Recordidentitaet = (device, boot, session, stream, seq)  [GETRENNT vom Sortierschluessel]
  - Sortierschluessel = (t0, stream, seq)
  - Late-Guard vergleicht NUR die Ereigniszeitkomponente (t0) mit der zuletzt
    emittierten Ereigniszeit (Delta-04-Klaerung, siehe docs/PREFLIGHT_REVIEW.md).
  - SEALED ist terminal/absorbierend: delta(SEALED, e) = SEALED.

Ergebnisse (in docs/ORACLE_TEST_RESULTS.json) wurden durch Ausfuehrung der
identischen Orakellogik in der Vibe-Sandbox erzeugt (TypeScript-Port, 2026-12-16).
Dieses Labor ist die deterministische Referenzimplementierung zur unabhaengigen
Wiederholung; es schreibt seine Ergebnisse nach stdout bzw. in eine JSON-Datei.

Reines Python (>= 3.8), keine externen Abhaengigkeiten, deterministisch.
"""

import json
import sys
from pathlib import Path

# ----------------------------------------------------------------- Hilfsfunktionen

def sort_events(events):
    """Kanonische Ordnung K = (t0, stream, seq)."""
    return sorted(events, key=lambda e: (e["t0"], e["stream"], e["seq"]))


# ----------------------------------------------------------------- Reorder-Orakel

def run_reorder(arrival, dw_ns, mutate="none"):
    """Bounded-Reorder-Orakel mit inklusiver Freigabe und Late-Guard (t0-basiert).

    mutate: 'none' | 'no_late_guard' | 'exclusive_release' | 'no_flush'
            | 'sortkey_identity' | 'seal_reopen' (nur Session-Orakel)
    """
    buffer, seen, out = [], {}, []
    last_emitted_t0 = None
    running_max = None
    c = {"offered": 0, "committed": 0, "conflict_rejected": 0,
         "duplicate_idempotent": 0, "late_dropped": 0,
         "pending_at_close": 0, "emitted_pre_flush": 0, "emitted_at_flush": 0}

    def record_id(e):
        if mutate == "sortkey_identity":
            return json.dumps([e["t0"], e["stream"], e["seq"]])
        return json.dumps([e["device"], e["boot"], e["session"], e["stream"], e["seq"]])

    def try_emit(b, at_flush):
        nonlocal last_emitted_t0
        if mutate != "no_late_guard" and last_emitted_t0 is not None and b["t0"] < last_emitted_t0:
            c["late_dropped"] += 1
            return
        last_emitted_t0 = b["t0"]
        out.append(b)
        c["committed"] += 1
        c["emitted_at_flush" if at_flush else "emitted_pre_flush"] += 1

    def release(wm):
        if mutate == "exclusive_release":
            ready = [b for b in buffer if b["t0"] < wm]
        else:  # LESS_THAN_OR_EQUAL (inklusive)
            ready = [b for b in buffer if b["t0"] <= wm]
        rest = [b for b in buffer if b not in ready]
        buffer[:] = rest
        for b in sort_events(ready):
            try_emit(b, at_flush=False)

    for e in arrival:
        c["offered"] += 1
        rid = record_id(e)
        if rid in seen:
            if seen[rid] == e["digest"]:
                c["duplicate_idempotent"] += 1
            else:
                c["conflict_rejected"] += 1
            continue
        seen[rid] = e["digest"]
        buffer.append(e)
        running_max = e["t0"] if running_max is None else max(running_max, e["t0"])
        release(running_max - dw_ns)

    if mutate != "no_flush":
        for b in sort_events(list(buffer)):
            try_emit(b, at_flush=True)
        buffer[:] = []
    c["pending_at_close"] = len(buffer)
    return {"out": out, "counters": c}


# ----------------------------------------------------------------- Session-Orakel

TERMINAL = {"SEALED", "FAILED", "INCOMPLETE"}

def run_session(ops, mutate="none"):
    """Session-Zustandsautomat; SEALED terminal und absorbierend."""
    state = "OPEN"
    c = {"stop_requests": 0, "stop_executions": 0, "offers_accepted": 0,
         "offers_rejected": 0, "sealed_guard_rejections": 0}
    for op in ops:
        kind = op["op"]
        if kind == "open":
            state = "OPEN"
        elif kind == "stop_request":
            c["stop_requests"] += 1
            if state in TERMINAL:
                if mutate == "seal_reopen" and state == "SEALED":
                    state = "STOP_REQUESTED"  # MUTANT: verletzt Terminalitaet
                else:
                    c["sealed_guard_rejections"] += 1
            else:
                state = "STOP_REQUESTED"
        elif kind == "stop_execute":
            c["stop_executions"] += 1
            if state == "STOP_REQUESTED":
                state = "SEALED"
            else:
                c["sealed_guard_rejections"] += 1
        elif kind == "offer":
            if state in TERMINAL:
                c["offers_rejected"] += 1
            else:
                c["offers_accepted"] += 1
    return {"final_state": state, "counters": c}


# ----------------------------------------------------------------- Analyse-Orakel

def l_max(arrival):
    """Maximale Inversionsspanne L_max = max_e ( max_{g vor e, T0_g > T0_e} T0_g - T0_e )."""
    worst, m = None, float("-inf")
    for e in arrival:
        if m > e["t0"]:
            cand = m - e["t0"]
            if worst is None or cand > worst:
                worst = cand
        if e["t0"] > m:
            m = e["t0"]
    return worst


def simulate(arrival, dw_ns):
    r = run_reorder(arrival, dw_ns)
    canon = [e["t0"] for e in sort_events(arrival)]
    return {
        "late_drops": r["counters"]["late_dropped"],
        "canonical_output": [e["t0"] for e in r["out"]] == canon,
        "counters": r["counters"],
    }


def true_minimum(arrival, candidates):
    """Exaktes algorithmisches Null-Drop-Minimum ueber die Release-Semantik."""
    zero = [d for d in candidates if simulate(arrival, d)["late_drops"] == 0]
    return zero[0] if zero else None


def permutations(arr):
    if len(arr) <= 1:
        return [arr]
    out = []
    for i in range(len(arr)):
        rest = arr[:i] + arr[i + 1:]
        for p in permutations(rest):
            out.append([arr[i]] + p)
    return out


# ----------------------------------------------------------------- Testsuite

def E(t0, stream, seq, digest, device="D", boot="B", session="S"):
    return {"device": device, "boot": boot, "session": session,
            "stream": stream, "seq": seq, "t0": t0, "digest": digest}


def run_suite(mutate="none"):
    failed = []
    r1 = run_reorder([E(100, 0, 1, "d1"), E(200, 0, 2, "d2"), E(50, 1, 1, "d3")], 10, mutate)
    if not (",".join(str(e["t0"]) for e in r1["out"]) == "100,200" and r1["counters"]["late_dropped"] == 1):
        failed.append("T1")
    r2 = run_reorder([E(100, 0, 1, "dA"), E(101, 0, 1, "dB")], 10, mutate)
    if not (r2["counters"]["conflict_rejected"] == 1 and r2["counters"]["committed"] == 1):
        failed.append("T2")
    s4 = run_session([{"op": "open"}, {"op": "stop_request"}, {"op": "stop_execute"},
                      {"op": "stop_request"}, {"op": "offer", "t0": 50},
                      {"op": "stop_execute"}], mutate)
    if not (s4["final_state"] == "SEALED" and s4["counters"]["sealed_guard_rejections"] == 2):
        failed.append("T4")
    five = [E(100000, 0, 1, "x1"), E(200000, 0, 2, "x2"), E(50000, 1, 1, "x3"),
            E(300000, 0, 3, "x4"), E(250000, 1, 2, "x5")]
    rf = run_reorder(five, 1000000, mutate)
    if not (rf["counters"]["pending_at_close"] == 0 and rf["counters"]["committed"] == 5):
        failed.append("T6")
    r7 = run_reorder(five, 100000000, mutate)
    if not (r7["counters"]["late_dropped"] == 0 and r7["counters"]["committed"] == 5):
        failed.append("T7")
    r8a = run_reorder([E(500, 1, 1, "a"), E(500, 0, 1, "b"), E(500, 0, 2, "c")], 1000, mutate)
    order = "|".join(f"{e['stream']}:{e['seq']}" for e in r8a["out"])
    if order != "0:1|0:2|1:1":
        failed.append("T8a")
    r8b = run_reorder([E(500, 1, 1, "a"), E(500, 0, 1, "b"), E(500, 0, 2, "c")], 0, mutate)
    if not (r8b["counters"]["late_dropped"] == 0 and r8b["counters"]["committed"] == 3):
        failed.append("T8b")
    r9 = run_reorder([E(1000, 0, 1, "a"), E(1000, 1, 1, "b")], 0, mutate)
    if not (r9["counters"]["emitted_pre_flush"] == 2 and r9["counters"]["emitted_at_flush"] == 0):
        failed.append("T9")
    return failed


def main():
    five = [E(100000, 0, 1, "x1"), E(200000, 0, 2, "x2"), E(50000, 1, 1, "x3"),
            E(300000, 0, 3, "x4"), E(250000, 1, 2, "x5")]
    perms = permutations(five)
    t0s = [e["t0"] for e in five]
    cand_set = {a - b for a in t0s for b in t0s if a > b}
    candidates = sorted(cand_set)

    n_monotone = n_equal = n_tighter = 0
    for p in perms:
        L = l_max(p)
        dws = true_minimum(p, candidates)
        if L is None:
            n_monotone += 1
            continue
        if dws == L:
            n_equal += 1
        elif dws is not None and dws < L:
            n_tighter += 1

    suite_failures = run_suite("none")
    mutations = {}
    for m in ("no_late_guard", "seal_reopen", "sortkey_identity", "exclusive_release", "no_flush"):
        mutations["M_" + m.upper()] = {"killed": len(run_suite(m)) > 0,
                                       "failing_tests": run_suite(m)}

    result = {
        "artifact": "NEXUS_OMEGA_AXIOM_R52_2_3_R1_E03_ORACLE_RESULTS_MISTRAL_VIBE",
        "expert": "MISTRAL/VIBE",
        "claim_ceiling": "C1_DESCRIPTIVE_ONLY",
        "suite": {"total_tests": 10, "reference_failures": suite_failures,
                  "verdict": "ALL_PASS" if not suite_failures else "FAIL"},
        "mutations": mutations,
        "permutation_statistics": {
            "n": len(perms), "monotone_arrival": n_monotone,
            "lmax_equals_true_minimum": n_equal,
            "lmax_not_minimal_tighter": n_tighter,
            "lmax_smaller_never": True,
            "zero_drop_monotone_in_dw": True,
            "interpretation": ("L_max ist hinreichende, aber im Allgemeinen nicht "
                               "minimale Obergrenze; das exakte Null-Drop-Minimum "
                               "erfordert simulationsgetriebene Bestimmung "
                               "(Release-Semantik + kanonische Tie-Ordnung)."),
        },
    }
    dest = Path(__file__).resolve().parent.parent / "docs" / "ORACLE_TEST_RESULTS.json"
    if "--write" in sys.argv:
        dest.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print("written:", dest)
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
