# Ω NEXUS / GEEP — workflow benchmark v0.1
Separate workflow quality from app gate status; no threshold or authority changes.
Measure real episodes, not model brand or claimed inner thought. CP50 retrospective
has three major execution attempts (two invalid harness, one passing exact G600).
Whole-round cost is unknown. G600 host elapsed 768s is a component, not round cost.
Invalid fraction 2/3 is descriptive for this scope only; not a model score.

Before each comparable trial, commit task inputs, oracle revision, environment
and dependency unit, selected metric vector and planned variant. Use identical
workload, constraints and evidence expectations; record per-episode receipts,
including invalid/aborted runs and cost. Independently review outcome; preserve
unknowns. Count actual end-to-end wall/active time, calls and tokens only when
observable. Do not equate elapsed instrumentation time to active agent time.
If a cost metric is unavailable do not assign zero. No weighted scalar ranking.
Quality vector all PASS on both sides is necessary for observed Pareto gain
(no worse measured cost dimension, strictly better at least one), not proof of
noninferiority in the population. Compare matched pairs with independent units,
report sample count and variation; no inferential claim for one pair. No
re-running physical tests merely to benchmark the agent. Integrate with
Experience Compass through its append-only retrospective/prospective contracts.
Security and physical gates remain external. Benchmark labels are not trusted
attestations. No automatic action or self-approval.

Run: python -m unittest -q
Describe: python benchmark.py CP50_RETROSPECTIVE.json
Compare: python benchmark.py baseline.json candidate.json
