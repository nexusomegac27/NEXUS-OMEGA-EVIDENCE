# Ω NEXUS Knowledge Hive — v1 | CP85
**Active locally as a read-only resolver; not an agent, authority, production deployment or App dependency.**
The iceberg is a view of one graph, not separate copies of the knowledge.

| Layer | Content | Function |
|---|---|---|
| 0 | Authority, identity charter, claim/scope | Who may decide and what cannot be inferred |
| 1 | Evidence and App | Hashes, observations, source, negative evidence; measured reality before interpretation |
| 2 | GEEP, ANAGNORISIS, KAIROS, GNOMON, BTRF, VIGIL | Exactly six accountable research lanes |
| 3 | IMMUNIS/NX-SIRA, collective CE1, ASCA | Shared patterns and shadow prototypes; no seventh lane |
| 4 | WAKE / execution order | Relevant fragments retrieved at task start; no permission generated |

Every living fragment gets a stable ID, aliases, dependencies, maturity, original evidence reference, explicit remaining uncertainty, and activation limit. New evidence is appended with a supersession relation, never erased. Conflicting evidence is retained and adjudicated; no trust vote by model count. Observation → hypothesis → counterexample → scoped validation → qualified adoption remain distinct. Benchmarks have frozen definitions; GNOMON scores only independently with coverage and actual effort (missing=null). Promotion requires evidence for the intended context, separate authorization and an operational rollback/reconciliation plan. A metaphor may inspire a design, never count as a proof.

## Use
At a pinned checkout of the current Evidence branch and after existing WAKE/anchor verification, read the catalog hash from the pinned anchor. From this research root:
```
python experiments/learning/nexus_knowledge_hive.py --root . --catalog memory/NEXUS_KNOWLEDGE_HIVE_V1.json --sha256 CATALOG_SHA_FROM_PINNED_ANCHOR --task app-start
python experiments/learning/test_cp85_hive.py .
```
Routes: app-start, artifact-recovery, hypothesis, rollback, orientation. All bound references are hash-validated; only relevant dependency closures are returned. The resolver is read-only and grants nothing. Its 5 route and 7 negative control tests are local, not live App tests. The historical registry remains the append-only source of custody, not replaced by this catalog. Private bytes stay private; only hash/approved sanitized metadata in Evidence. Encrypted independent replica and restore drill still pending (separate infrastructure authority). Attachment recovery is explicit; avoid blind searches and duplicate payloads.

## Incremental learning contract
Mistral uses the current graph and returns at most 2–3 consequential new decisions with evidence/negative controls and proposed node deltas (including supersedes, confidence limits, applicable scope, resource measurements). AXIOM reviews and appends the next version; no recursive self-modifying gate or autonomous authority. No all-lanes busywork if no material delta. Missing evidence is located exactly or NOT_RUN; do not fabricate. Main work remains Nexus_App/Oppo. Cursor out of current research, reserved joint acceptance and private infrastructure oversight.
