# 23 — REPRODUCIBLE ENTRYPOINT AND LOGS (R47-09)

## Entrypoint

- Program: 22_R47_09_FRAMEWORK_RUNNER.js (pure JS, no dependencies).
- Engine: Node.js >= 18 or any ES2020 engine. No network, no install.
- Exact command and expected output: see 17_FRAMEWORK_README.md (Quickstart).
- Selective sections: `main({ sections: [...] })` with SMT, MET, FUS, SO, CIA, ACE, WIRE, SYS, SYM, PHYANA.

## Accepted-run log (summary)

- Date: 2026-12-01 (fixed constant inside the program; no wall-clock dependency).
- Result: ALL_PREREG_CHECKS_PASS, 63/63.
- Determinism: two runs byte-identical.
- Results record: 26_RUN_RESULTS_R47_09.json,
  SHA-256 68666657d6a8a23a5ba14f2909b7834166e4dd4c985c4ff426b2f7ece1895c5d.
- Per-module: FW-02 12/12, FW-03 4/4, FW-04 6/6, FW-05 4/4, FW-06 9/9, FW-07 17/17, FW-08 5/5, FW-09 6/6.

## Key observed metrics (from the accepted run)

- SMT: window 200 in / 1 out; gap 200 ms flagged; abort at 70/200 typed; forged receipts rejected.
- MET: rate 100.0 Hz class; p95 dt < 12 ms; ADEV(1 s), ADEV(10 s) finite positive; effRank 1.25 vs 2.00.
- FUS: semigroup < 1e-12; Joseph==naive 1.04e-17 (optimal), naive NON_PD under adversarial gain;
  fake-Joseph scalar 1e-14 class vs vector gap > 1e-3; moments 2.2e-16; NEES ratio 1.75.
- SO: transfer rmse < baseline; irrelevant control worse; EGRR 10 enqueued / 4 OVERLOAD_DROP.
- CIA: harmful conformity and beneficial revision both > 0 with denominators; ordering reported, not forced.
- WIRE: 12 counterprobes + positives all typed as designed.
- SYS: recovery discarded 1 staged, committed ledger wins; fence enforced; exact restore by digest.
- SYM: 4-gate conjunction adopts only in the all-pass case.

## Replay discipline

- If your SHA-256 of RUN_RESULTS.json differs, STOP: the run is not reproducible in your
  environment; do not proceed to adjudication on a divergent record. Report the divergence.
