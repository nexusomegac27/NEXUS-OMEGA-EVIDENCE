# Ω NEXUS OMEGA — CHECKPOINT 44 / R52_20_2 R5.3 AXIOM INTAKE

DATE=2026-12-25 | AUTHORITY=AXIOM  
PARENT=CP43 order `cbf553f0f63637e4b959d0e7f757bbd15a1f00e7`  
RETURN=R5.3 / VC60  
CLAIM_CEILING=C1_DESCRIPTIVE_ONLY  
G600=PASS_REPORTED_AND_RETURN_BYTES_VERIFIED; RAW_REPLAY_NOT_REPRODUCED_BY_AXIOM  
R5_STATUS=OPEN_PENDING_AXIOM_EVIDENCE_ADJUDICATION  
PHYSICAL=NOT_RUN | G3600=NOT_RUN | RELEASE/MERGE/PRODUCTION=NOT_AUTHORIZED  
NEXT=MISTRAL_TRANSFER_OF_EXISTING_HASH_BOUND_EVIDENCE_ONLY; NO_NEW_RUN

## 1. AXIOM intake: what was verified

The attached outer return was read from the provided workspace copy and rehashed:

- Outer ZIP: 35,393 bytes, SHA-256 `f6449fbc84d4ba80bceaed347511553f7719e644cec284ea738f3fb9a048fe90`, CRC PASS.
- Embedded sanitized return ZIP: 13,939 bytes, SHA-256 `9026911f540c5407d2a6dca54363f099343f74ba7b5efd44a3cbf50cfa49366c`, CRC PASS.
- Evidence manifest: SHA-256 `b60caae3f7cad97ac7faeb56599cc858be323e5584b7b58d982fd90e9916ef45`; detached sidecar matches.
- The three manifest-declared payload members were independently byte/hash matched. The embedded manifest and sidecar also match their declared bytes and hashes.
- The attached package carries 40 manifest references: 3 archive-contained payload entries and 37 local-only references. The 37 local-only entries were not present in the attached package and were not rehashed by AXIOM.

The report and receipts state that VC60 passed one 600-second API35 emulator run: JUnit 1/1 PASS; nominal deadline-to-SEAL_OK 78,440.8754 ms against 120,000 ms; 119,998 rows; maximum stored event gap 10 ms for each stream; raw replay and envelope hashes PASS; no retry or VC61. This is material progress over the preserved VC59 failure at 141,042 ms. AXIOM has verified the return’s byte custody and internal consistency, not yet reproduced the raw database/segment/envelope replay from the local-only gate payload.

## 2. GitHub causal chain

The R5.3 anchor is present in the public evidence branch `axiom/r19-g5-g8-continuation-20261221`. GitHub comparison shows the anchor commit `0bf123cc176766c29c811746f73320bd5b3b15ac` is one commit after CP43, with the artifact index as its only changed file. The remote index has 29 JSONL rows; the new R5.3 row points to the R5.2 failure, preserves the R5.2 prefix, and names CP43 as its checkpoint.

A stale sentence in the R5.3 executive report says the R5.3 anchor row is “planned.” The committed anchor and remote readback show it was completed. This checkpoint records the correction append-only; the R5.3 return was not edited.

## 3. Material evidence gaps for independent adjudication

The current attachment does not include the local-only R5.3 gate evidence or source capsule. The exact manifest bindings are:

| Required item | Bytes | SHA-256 |
|---|---:|---|
| `runtime/r53/p3/gate600/gate-receipt.json` | 3,679 | `519b7424f74407a5d688de77c308405fb8452bb57013b8d943a9b528f60f279a` |
| `runtime/r53/p3/gate600/independent-verification.json` | 2,804 | `f764d7f169d6171d33b7f657985d5f54906800a52884928141ada12eb6a6f33c` |
| `runtime/r53/p3/gate600/evidence.tar` | 75,788,800 | `47abf3677058473c728b0c85cdc29739e2c9a47af6269d11c9a7391bcba265e0` |
| `runtime/r53/p3/source-capsule/vc60-source-capsule.zip` | 199,390 | `03b91682b50b54b13c78406ca4c0437968bba1b216566b0b8a7dfb5d1e110a2c` |
| `runtime/r53/p3/source-capsule/capsule-manifest.json` | 6,458 | `e942b46916039272531c0aa5bcdbc87c2af98af80425021bd1b5f895eda478d9` |
| `runtime/r53/p3/source-capsule/capsule-verification.json` | 6,985 | `414e5700c8147db492781c00e519907a733d1e4a66859b0ecd824d70bf20c055` |
| `runtime/r53/p3/source-capsule/changed-files.json` | 4,526 | `e5034c0d6ce35194991afe1f47c3a5656fa326b480dca08dba1c5b4cf35c6912` |

The reported build-source commit `a7d8147c34679b2851f7cbda1cdd2bc8b5e49387` is not fetchable from the public evidence repository (GitHub returned 422, “No commit found”). This agrees with the report’s `branch_locator=NOT_PRODUCED`; it does not disprove the local source identity. The hash-bound source capsule is required for Cursor’s exact-source adoption and AXIOM’s source review. No source was published by this checkpoint.

## 4. Immediate continuation order

Mistral’s next action is a custody-only transfer of the already-existing files listed above through an authorized private GitHub-accessible location. Preserve every listed path, byte count and hash. Do not rerun the gate, rebuild, edit source, reserve VC61, touch a physical device or publish raw emulator data to the public evidence branch. If the private GitHub destination is not configured, report that concrete destination constraint and keep the artifacts unchanged.

After delivery, AXIOM will independently rehash the source capsule and gate evidence, replay the database/segment/envelope predicates from the preserved evidence, and adjudicate the exact VC60 source and final state. A passing R5.3 report is not promoted beyond C1 emulator evidence. Once adjudicated, Cursor receives the exact hash-bound VC60 source/build handoff for final integration and the separately authorized next live phase. R5 closes only after the required evidence adjudication is recorded.

