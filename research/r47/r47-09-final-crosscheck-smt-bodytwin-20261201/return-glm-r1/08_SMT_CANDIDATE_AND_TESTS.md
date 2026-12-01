# 08 — SMT CANDIDATE AND TESTS (R47-09-SMT)

## Candidate

R47-09-SMT-V0.3 (pure JS reference): event-time window [t0,t1) half-open on the monotonic
base; arrival/deadline/commit separate; wall/UTC anchor separate; drain with bounded timeout;
typed statuses (COMPLETE, PARTIAL, EMPTY_ABORT, DRAIN_TIMEOUT, INTERRUPTED,
REJECTED_CONCURRENT, WINDOW_OVERFLOW_REJECTED); raw retained including excluded/late/invalid
events; independent bound-receipt verifier recomputes per-sensor counts and raw SHA-256 from
the bound event list and rejects cross-session/boot/window forgeries.

Relation to prior artifacts: SMT_REFERENCE.zip (SHA-256 5081cf19..., 9 members, DEFLATE)
rehashed MATCH against the order manifest; V0.1 25/25 + 2 counterprobes and V0.2 17/17
JVM replays are carried from 07_AXIOM_REPLAY_RECEIPT.json as [C] (not re-executed here;
no JVM in sandbox).

## Executed tests (all EXECUTED PASS unless stated)

| ID | Expected | Result |
| --- | --- | --- |
| SMT09-01 | WINDOW_ENFORCED | PASS (200 included, 1 outside, t1 exact) |
| SMT09-02 | HALF_OPEN_OK | PASS (t0 in, t1 out, late wake extends nothing) |
| SMT09-03 | MONOTONIC_BASE_OK | PASS (wall jump +61 s recorded, inclusion unchanged) |
| SMT09-04 | LATE_BATCHED_FLAGGED | PASS (arrival after close, event time valid) |
| SMT09-05 | RECEIPT_REJECTED | PASS (session and digest forgeries rejected; genuine accepted) |
| SMT09-06 | ANOMALIES_FLAGGED | PASS (duplicate, out-of-order, identity substitution) |
| SMT09-07 | NO_FALSE_COMPLETE | PASS (empty->EMPTY_ABORT, short/gap->PARTIAL, 200 ms gap flagged) |
| SMT09-08 | DRAIN_TIMEOUT_TYPED | PASS |
| SMT09-09 | DIGEST_CROSSBOUND | PASS (receipt digest == recomputed digest) |
| SMT09-10 | ABORT_TYPED | PASS (INTERRUPTED at 70/200 samples, no silent resume) |
| SMT09-11 | IDEMPOTENT | PASS (concurrent start rejected; retry replays committed receipt) |
| SMT09-12 | DESIGN_ONLY | NOT_RUN (physical clock reference requires external reference + device) |

## Profile policy (carried, purpose-derived, no universal calibration claim)

P01 30 s diagnostic / P02 120 s stationary / P03 600 s noise / P04 3600 s exploratory;
50 ms edge/gap provisional at nominal 100 Hz, frozen before acquisition. First future physical
block: 30 s diagnostic + three separately sealed 120 s stationary sessions, both streams,
no auto retry — only after Cursor integration and separate authority.

## Honest limits

No Android adapter executed; no device; sensor identity can be fabricated by an untrusted
producer (only structural cross-binding is enforced); no hardware clock calibration.
