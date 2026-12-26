# Ω GEEP/BECE v0.4 — Offline Research Shadow

The user-supplied GEEP/BECE v0.4 prototype is stored here as an isolated research tool for the R52_20_2 investigation. It is not integrated into Android sensor processing and has no access to ADB or an app database. It cannot change a production gate, issue a permission, validate a claim, or substitute for an independent reviewer.

Source ZIP: 1,350,481 bytes, SHA-256 `ab14205be1207d7e00472830c661ee6c09adabb8b5a9006ca14831bfd6daf85e`; predecessor v0.3 SHA-256 `b6eb00218768fa29eb77772dc6c7cc70a22bed326c9acd64f67e323054d3071b`. `SOURCE_SHA256SUMS.json` binds every included prototype/reference file. Original source was not modified; `nexus_shadow.py` and this file are AXIOM additions.

Run in this directory:

```sh
python3 -m unittest discover -s curiosity_fw/tests -t .
python3 nexus_shadow.py curiosity_fw/fixtures/compass_cases.jsonl
```

The runner reads JSONL and prints advisory suggestions; it performs no ledger or repository write. Numeric citation fields must be explicitly supplied: missing or unknown is not zero. The provided cases are synthetic. Priors, weights, quota, and bands are heuristic and uncalibrated. The runner is not connected to the prototype's `pipeline.py`; routing is advisory, never a truth decision. The prototype's original `agent_point.py` is a reconstruction. Local hash chaining has no proven external anchoring or multi-writer atomicity. Evaluate separately before any live integration.


## Continuing subordinate research branch

The operator directs this work to continue as a subordinate research branch alongside R52; the live investigation remains the main task. The synthetic prototype is an advisory offline component, and the next research program is recorded in CP48 §7.

The separately supplied R0 crossvalidation narrative (`NEXUS_~1(20261226-104534).MD`, SHA-256 `c331a95602a7420fefa111a7a7fe68017286550cb53ddf2047d5946274420c16`) describes an agent point with privilege/drain/parent/mode/falsifier/budget/corridor guards and a close through `CuriosityGate.decide()`. The reconstructed v0.4 agent point instead accepts `open_permit(target_hash)`, checks the in-memory allowlist/issuance, and its close returns a fixed self-certification rejection while echoing the witness. The R0 narrative is not original source code; these behaviors cannot be claimed equivalent.

AXIOM directly observed that a permit target refused on repeat in one instance is accepted in a fresh `AgentPoint` instance, and a caller-supplied witness value is echoed. Thus there is no evidence of cross-process one-read enforcement or independent witness validation. The prototype is not an OS security boundary; ledger append durability and multi-writer atomicity remain unproven.

## Experience Compass R1 — living research memory

Operator directive (2026-12-26): carry GEEP forward across Nodes and accounts as a subordinate, evidence-driven orientation compass. The independent replay extension is in [experience_compass_r1](experience_compass_r1/README.md), with the persistent sanitized [experience ledger](experience_compass_r1/EXPERIENCE.jsonl), [CP48 adjudication](experience_compass_r1/CP48_ADJUDICATION_AND_NEXT.md), and a push-scoped read-only refresh workflow. Use this contract at upcoming research returns; no changes to original v0.4, no autonomous permission, no app gate or inference of efficiency. Prospective plans must be published before execution and independently reviewed; historical CP48 experiences are retained as reported memory only. If unavailable, report the GEEP gap and continue the authorized R52 work.

## CP49 adapter delivery and next learning cycle (2026-12-26)

The exact CP48 adapter and adapter tests are now stored beside the archived v0.4 prototype as additive files; original manifest remains historical. Their source hashes and independent 85-test rerun plus first-write missing-tail counterexample are in [CP48_GEEP_ADAPTER_INTAKE.md](CP48_GEEP_ADAPTER_INTAKE.md). The original report remains private (hash bound). Next order: [CP49](../../checkpoints/49_NEXUS_OMEGA_AXIOM_R52_20_2_R6_3_QUALIFIED_REPAIR_AND_GEEP_LEARNING_ORDER_20261226_R0.md), §4: bounded working-set view, correction of missing-tail recovery, prospective experience and matched efficiency study. No GEEP failure blocks authorized R52 work.
