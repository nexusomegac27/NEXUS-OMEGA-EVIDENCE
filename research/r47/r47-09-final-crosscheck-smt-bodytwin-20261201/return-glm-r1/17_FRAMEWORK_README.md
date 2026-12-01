# 17 — FRAMEWORK README (R47-09-FW, GLM R1)

A minimal, coherent, executable vertical slice consolidating R47-01..R47-08 into nine modules
(FW-01..FW-09). Alternative smaller architectures are allowed per the contract; this one keeps
every mandatory claim traceable to a test, an oracle, and a source.

## Quickstart (local replay)

Requirements: Node.js >= 18 (or any ES2020 engine). No dependencies, no network, no install.

```bash
# 1) run the full vertical slice (writes RUN_RESULTS.json next to the runner)
node -e "const fs=require('fs');const src=fs.readFileSync('22_R47_09_FRAMEWORK_RUNNER.js','utf8');const main=new Function(src+'\\nreturn main_r47_9;')();main({}).then(r=>{fs.writeFileSync('RUN_RESULTS.json',r);const j=JSON.parse(r);console.log(j.summary.acceptance, j.summary.pass+'/'+j.summary.totalChecks)})"

# 2) expected output
# ALL_PREREG_CHECKS_PASS 63/63
# 3) expected results SHA-256
sha256sum RUN_RESULTS.json   # 68666657d6a8a23a5ba14f2909b7834166e4dd4c985c4ff426b2f7ece1895c5d
```

Selective sections: `main({ sections: ['SMT','FUS'] })` etc. (SMT, MET, FUS, SO, CIA, ACE,
WIRE, SYS, SYM, PHYANA).

## What it demonstrates

synthetic raw capture -> timing/quality receipts (FW-02/03) -> metrology scope -> variable-dt
fusion oracles (FW-04) -> scoped skill transfer (FW-05) -> CIA/ACE provenance mechanics (FW-06)
-> strict wire + independent verdict + separate authority (FW-07) -> transactional effect +
independent readback + exact rollback (FW-08) -> four-gate symbiosis adoption (FW-09).

## Boundaries

Reference-scale only. No production paths, no HTTP/SQLite, no Android, no LLM arms, no
physical claims. Dispositions: see 06. What NOT to build: see 24.
