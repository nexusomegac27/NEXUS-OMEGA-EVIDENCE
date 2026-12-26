# Ω GEEP/BECE v0.4 — Offline Research Shadow

The user-supplied GEEP/BECE v0.4 prototype is stored here as an isolated research tool for the R52_20_2 investigation. It is not integrated into Android sensor processing and has no access to ADB or an app database. It cannot change a production gate, issue a permission, validate a claim, or substitute for an independent reviewer.

Source ZIP: 1,350,481 bytes, SHA-256 `ab14205be1207d7e00472830c661ee6c09adabb8b5a9006ca14831bfd6daf85e`; predecessor v0.3 SHA-256 `b6eb00218768fa29eb77772dc6c7cc70a22bed326c9acd64f67e323054d3071b`. `SOURCE_SHA256SUMS.json` binds every included prototype/reference file. Original source was not modified; `nexus_shadow.py` and this file are AXIOM additions.

Run in this directory:

```sh
python3 -m unittest discover -s curiosity_fw/tests -t .
python3 nexus_shadow.py curiosity_fw/fixtures/compass_cases.jsonl
```

The runner reads JSONL and prints advisory suggestions; it performs no ledger or repository write. Numeric citation fields must be explicitly supplied: missing or unknown is not zero. The provided cases are synthetic. Priors, weights, quota, and bands are heuristic and uncalibrated. The runner is not connected to the prototype's `pipeline.py`; routing is advisory, never a truth decision. The prototype's original `agent_point.py` is a reconstruction. Local hash chaining has no proven external anchoring or multi-writer atomicity. Evaluate separately before any live integration.
