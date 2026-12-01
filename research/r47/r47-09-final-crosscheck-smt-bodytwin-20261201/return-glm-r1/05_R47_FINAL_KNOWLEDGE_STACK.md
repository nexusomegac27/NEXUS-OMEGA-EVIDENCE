# 05 — R47 FINAL KNOWLEDGE STACK (consolidated by module)

## FW-01 EVIDENCE & CUSTODY
Immutable raw identity (SHA-256 over exact bytes), manifest + receipt ledger, source-byte vs
derived-data distinction, duplicate-path and alias detection. Custody stays read-only for
experts. Anchors: root c0691c7f..., R47-08 order 340e31d4..., R47-09 R1 order b797e1f5...

## FW-02 TEMPORAL & SMT
Event time (elapsedRealtimeNanos base) determines inclusion in [t0, t1); arrival, deadline,
commit are separate fields; wall/UTC anchor separate; half-open windows; no invented samples;
typed INTERRUPTED/DRAIN_TIMEOUT/PARTIAL/EMPTY_ABORT; independent bound-receipt verification
recomputes counts + raw digest from the bound event list. Profiles are purpose-derived:
SMT-P01 30 s diagnostic, P02 120 s stationary, P03 600 s noise/autocorrelation, P04 3600 s
exploratory drift; 50 ms edge/gap policy is a provisional pilot policy at nominal 100 Hz.
Historical R09 r00 root replay: nominal 120 s not achieved (ACC 87.041/32.830/76.041 s,
GYRO 86.941/32.720/75.931 s), cause UNKNOWN, never silently rerun.

## FW-03 METROLOGY
Coverage receipts (median/p95 dt, gaps vs policy), identifiability via Fisher-information
rank/conditioning, uncertainty via overlapping Allan with explicit EDF caution; effective
information rank can differ under identical covariance (PHYANA09-01). No metrological
traceability without an external reference.

## FW-04 FUSION
Van Loan (scaling-squaring) discretization exact; semigroup consistency as oracle; Joseph
form is the only bounded update under adversarial/suboptimal gains; fake-Joseph exactly
optimal for scalar measurements only; typed failures (NON_PD, NON_FINITE, NON_SYMMETRIC);
sigma-point moments exact with orientation-mutant sensitivity; consistency monitored by
NIS/NEES + innovation autocorrelation; double-counting correlated sensors inflates NEES
(ratio 1.75 in synthetic MC). No SR-superiority claim from dual passing.

## FW-05 EGASO & EGRR
Skill = frozen, digest-bound snapshot with declared A0..A3 semantics; transfer valid only
in scope; negative transfer is a typed, expected outcome; retention checked against frozen
digest; EGRR is receipt -> classify -> bounded enqueue (10) with typed OVERLOAD_DROP;
equal budget != equal quality; irrelevant control separately named and costed.

## FW-06 CIA & ACE
Synthetic contamination arms C0..C4 with noisy perceived majority produce both harmful
conformity and beneficial revision with full denominators; no forced C4 advantage; no-exchange
control must be stable; sealed first findings; dissent and disputed ledger retained. ACE:
span/formula/table/code/units extraction with source registry binding; falsifiers: wrong
number, wrong experiment, fabricated source (typed), unsupported extrapolation (flagged).

## FW-07 WIRE & AGENT-BORDER
Strict raw JSON (duplicate keys, 1e999 -> typed NONFINITE, depth, trailing bytes); manifest
bound by digest/size with duplicate-entry detection; typed quarantine; evaluator verdict
independent of authorization; grants bound to subject/resource/digest/policy/epoch/expiry/
revocation and re-checked at effect time; receipts never authorize action; fence for
concurrency; all 12 R08 counterprobes now regressions with positive counterparts.
Agent-Border: public page is separate from private authority; live page verified accessible
(2026-12-01, 18180 chars; C1/WORM/API observed); update path via staging + backup + rollback +
independent live readback; no merge == deploy == WWW.

## FW-08 SYSTEM & RECOVERY
Two-phase journal (stage/commit) with crash-window recovery; committed ledger wins on
restart; independent readback with digest recompute; fence token for concurrency; exact
historical restoration by bytes (not flag toggles); rollback refused on rejected/never-adopted
objects. Real OS process kill and real HTTP/SQLite remain NOT_RUN in this sandbox.

## FW-09 BODY_TWIN & SYMBIOSIS
Adoption requires conjunctive gates G_FUS AND G_SO AND G_AB AND G_AUTH; each gate individually
falsifiable; wrong science with valid digest must not adopt; correct science with wrong
scope/authority must not adopt; effects persisted + readback + restorable. BODY_TWIN remains a
recoverable evidence baseline candidate (R47-BT-SYM-CP-0001/r00, PLANNED_NOT_BOUND);
device pose != body pose; no validated twin.
