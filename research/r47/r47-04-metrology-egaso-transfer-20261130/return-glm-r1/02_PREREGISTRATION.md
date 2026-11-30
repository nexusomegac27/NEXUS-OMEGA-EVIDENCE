# R47-04 GLM-R1 · 02_PREREGISTRATION — FROZEN before execution, 2026-11-30

OBJECT=R47-04-O-0001/r00; PARENT_ADJUDICATION=R47-03-A-0001/r00 (32cee16f2d8a87485f23c00322efea5f67eda50cf329b35bee669b96f9cc9551)
This document is frozen at execution time. After an accepted runner run, edits require a documented re-run (append-only deviation log, no silent mutation).

## Hypotheses / estimands (frozen, C1_DESCRIPTIVE_ONLY)
- H-M1: The known-vector affine calibration design X=[f^T,1] has rank 1 for one static orientation and rank 4 for six ±basis vectors per output channel (algebraic); rank is necessary but not sufficient metrologically.
- H-M2: An orthogonal left gauge O leaves predicted gravity norms exactly invariant (max norm difference 0 on synthetic data); unknown local g creates scale ambiguity (calibration + g not jointly identifiable from norms alone).
- H-M3: Exact finite stationary AR(1) variance of the mean, Var(X̄)=(γ0/n)·(1+2·Σ_{k=1}^{n-1}(1−k/n)ρ^k), reproduces the AXIOM finite-ESS anchors within 1e-9; asymptotic ESS diverges from finite ESS near ρ→1.
- H-M4: The AXIOM shared-bias anchors satisfy the analytic oracle u=sqrt(u_b²+u_e²/n) (true u_mean 0.020024984394500785) and NOT the naive sqrt((u_b²+u_e²)/n) (0.00223606797749979); simulation coverage with shared bias using the naive rule is far below nominal.
- H-M5: Block/window transformations materially change lag-1 autocorrelation when between-block level variance dominates (direction reproduced on synthetic fixture); classification only, no physical drift attribution (R47-OBS-0001 causal_attribution NOT_ESTABLISHED).
- H-SO: A deterministic EGASO V0.2 prototype can demonstrate harness properties (matched budgets, holdout custody, typed conflict semantics, rollback, abstention scoring, factorial noise channels C00/C01/C10/C11) without any claim of LLM-arm superiority; no expected winner between A0/A1/A2/A3.

## Seeds (LCG 1664525/1013904223 mod 2^32, frozen)
- Main 20261130; MET11 coverage MC 47021 (iid arm) / 47022 (AR(1) arm); MET12 shared-bias MC 47023; MET13 MC 47024; MET15 selection split 47025; MET16 split 47026; MET17 scenario 47027; MET18 mutation battery 47028; SO04 dev 47302, selection 47303, untouched final holdout 47301, timing 47304.
- No Date/Math.random in data paths; performance.now() only for SO04-T10 local timing (disclosed D-01).

## Tolerances (frozen)
- Anchor equality (exact AXIOM values): |Δ| ≤ 1e-9. Coverage simulation: absolute deviation vs analytic expectation ≤ 0.05 (Monte Carlo, ≥2000 reps). Rank/conditioning: tolerance 1e-9 relative. Timing: p95 wall-clock bound 1 s (local, informational). Statistical verdicts are descriptive; binomial 95% intervals computed for coverage claims.

## Holdout rules (frozen)
- SO04 final holdout inputs generated once from seed 47301, digest recorded BEFORE any arm runs; dev/selection arms never query holdout; scorer and task truth immutable during run; rollback restores pre-run state hash exactly.

## Budget (frozen)
- ≤12 searches, ≤20 primary objects, ≤2 transient retries (deep research); SO04 ≤3 candidate revisions per task, matched measured budgets across arms; one integrated harness (14_MET_WITNESSES_RUNNER.js).
- Stop criteria: ALL_PREREG_CHECKS_PASS, or a documented blocking environment gap; no forced PASS, correct abstention is a positive outcome.

## Witness list (frozen, 56 total)
- X-00a digest binding (prereg+self-disclosure SHA-256 equal in wrapper and results); X-00b hash primitives vs vectors (abc/empty/448-bit); X-00c anchor integrity (order ZIP SHA-256, manifest 9/9, sidecar MATCH).
- A-1 provenance chain R46_FINAL→R47-00→R47-01→R47-02→R47-03→R47-04 (5 edges, parent binding); A-2 registry R03 checks (active_route, prior_registry_sha256 49ce60c0…, sublane R47-SO-04 READY_NOT_DISPATCHED, cursor ONLY_AFTER_R47_10); A-3 time contract (external_time_attestation=false, offline2s_live_bound=false).
- MET01 byte-vs-canonical digest; MET02 affine ranks 1/4; MET03 near-collinear conditioning + unit scales; MET04 orthogonal gauge + unknown-g scale ambiguity; MET05 static bias vs unobservable dynamic gain; MET06 known-angle dynamic reference with time/angle error; MET07 shared-vs-independent covariance rank deficiency; MET08 exact finite AR(1) ESS anchors (3 cases); MET09 irregular OU weighted-mean variance vs iid; MET10 block/nonstationary sensitivity + overlapping-window dependence; MET11 coverage iid vs AR(1) with HAC/block correction (MC 2000 reps); MET12 shared-bias coverage reproduce T0005-class failure + analytic oracle; MET13 Jacobian vs joint Monte Carlo propagation; MET14 Allan/PSD support/EDF typed refusal (no universal τ≤T/10); MET15 chronological selection vs untouched final holdout (prequential optimism); MET16 reference error/validation-pose leakage; MET17 three conservation semantics + checkpoint restoration oracle + tuple-identity false-accept reproduction [(3,'a'),(3,'b')]→ACCEPT; MET18 V4 hardened reimplementation: 4 false-accept classes rejected + positive control accepted + one-defect mutation detection, classified REIMPLEMENTATION_FROM_ADJUDICATION.
- SO04-T01 receipt-vs-logical conservation semantics across arms; T02 duplicate ID changed payload typed conflict vs distinct IDs same value; T03 checkpoint/recovery conservation + false-PASS negative; T04 holdout custody/selection exposure/leakage; T05 A1 positive/negative outcome symmetry; T06 metrology transfer unseen rank/gauge/uncertainty cases; T07 training-log noise + outcome misbinding with clean evaluation; T08 source/evaluator tamper, stale knowledge/authority; T09 exact rollback + protected domain facts preserved; T10 local trigger p50/p95 measured cold/warm, overload stop.
- RET-01..RET-14: retained-design checks that prior SO-T01..T14 commitments remain binding in this return's design (quarantine, byte rule, matched budget, rollback, holdout exposure logging, etc.).
- C-1 ESS anchor consistency (03 member); C-2 affine rank + norm-gauge consistency; C-3 shared-bias oracle consistency; C-4 block-centering consistency (S01/S02/S03 direction).
- F-1 budget receipts within frozen limits; F-2 source register: ≥5 directly inspected current objects, ≥3 Nov-2026 primary (2610.19910, 2611.21847, 2611.25534), all entries dated 2026-11-30, HAC-DANIS and Bayesian-microaccelerometer QUARANTINE kept.
- H-1 stack = 19 files (17 contract + runner + results); H-2 gates: custodyRepoWrites===0, expert_writes='NOT_AUTHORIZED_DELIVERY_VIA_AUTHORIZED_PUBLIC_MIRROR', evaluator_or_holdout_changed===false, physical='DESIGN_ONLY', agent_self_approval='NO'.

## Acceptance (frozen)
- acceptance=ALL_PREREG_CHECKS_PASS iff all 56 witnesses PASS. Any FAIL → documented deviation (pre-freeze corrections logged as D-06+), re-run, freeze 00/02/14 at first accepted run.
- Claim ceiling: C1_DESCRIPTIVE_ONLY; formal_credit=NONE; production/expert_writes NOT_AUTHORIZED; next=AXIOM_ADJUDICATION_ONLY.
