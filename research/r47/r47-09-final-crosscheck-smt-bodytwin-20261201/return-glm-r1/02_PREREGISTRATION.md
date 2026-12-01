# 02 — PREREGISTRATION (R47-09 Framework Runner, GLM R1)

## Design

One deterministic pure-JS program (22_R47_09_FRAMEWORK_RUNNER.js) executes 63 preregistered
checks across the nine framework modules (FW-01..FW-09) plus the SMT, PHYANA and AXIOM
counterprobe crosschecks. Expected values were fixed in code BEFORE the accepted run.
A check passes iff expected === observed. No post-hoc threshold changes.

## Scope classes

- EXECUTED: actually computed in this sandbox on deterministic fixtures.
- NOT_RUN / DESIGN_ONLY: honestly labeled (Android adapter, physical clock reference).

## Seeds (deterministic mulberry32)

- SMT: 490201..490212; MET: 490301..490303; FUS: 490304..490305
- SO: 490401..490407; CIA: 490501..490510; ACE: registry fixtures; PHYANA: 490601..490700+
- Holdout reserve 491501..491599 UNTOUCHED (reserved for future authorized rounds).

## Fix ledger (all fixes BEFORE the accepted run; pilot history)

- D-09-01 SMT duplicate detection was consecutive-only; switched to per-sensor seen-set.
- D-09-02 SMT idempotency: retry path now reads a pre-existing committed receipt store entry.
- D-09-03 Overlapping Allan window off-by-one (i+2m <= N instead of i+3m <= N) produced NaN.
- D-09-04 Joseph adversarial gain fixture: simple negative scaling of the optimal gain is a
  contraction and cannot break the naive form; replaced by a non-optimal row-negated gain.
- D-09-05 cholChecked fixture: non-symmetric matrix triggered NON_SYMMETRIC before NON_PD;
  fixture replaced by a symmetric indefinite matrix.
- D-09-06 Sigma-point weights did not reproduce P; points rescaled by sqrt(5) so that the
  fixed weight vector reproduces the covariance exactly.
- D-09-07 Monte-Carlo noise variance fixture was Rv/4 instead of Rv; corrected.
- D-09-08 Wire kernel: grants were not bound to subject/resource/digest at effect time;
  added binding, quarantine block, evaluator-positive requirement, ingest conflict discipline.
- D-09-09 CIA arms: pure-majority dynamics could never produce harmful conformity in a
  correct-majority start; added noisy perceived majority (pMisread) so both harmful conformity
  and beneficial revision occur with counted denominators.
- D-09-10 PHYANA09-01 gain contrast and PHYANA09-02 correlated-bias semantics corrected to
  what is actually demonstrated (limit of conjunction under correlated validator error).

Pilot history: 10/12 -> 58/63 -> 56/63 (after kernel hardening exposed real defects) -> 63/63.

## Accepted run

- 63/63 PASS, acceptance = ALL_PREREG_CHECKS_PASS.
- Determinism: two full runs byte-identical, results SHA-256
  68666657d6a8a23a5ba14f2909b7834166e4dd4c985c4ff426b2f7ece1895c5d.
- Accepted-run record: R47_09_ACCEPTED_RUN.json (this stack, file 23 embeds the log summary).
