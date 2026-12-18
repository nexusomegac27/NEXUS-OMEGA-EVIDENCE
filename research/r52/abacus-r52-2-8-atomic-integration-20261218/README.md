# R52_2_8 · Atomic Integration & Source-Exact Convergence — ABACUS return

External examiner return for R52_2_8 (AXIOM order, VC29, scope FULL_A–G).

```text
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
TRUTH_AUTHORITY = NONE
CLAIM_PROMOTION = NO
CURSOR_ACTION = NONE
VERDICT = HOLD
```

## Artifact

| Field | Value |
|---|---|
| ZIP | `RETURN_R52_2_8_ABACUS.zip` |
| ZIP SHA256 | `0539bb3676b1b17134add84eea349abb008341c01115df2539d1376c21abbe85` |
| ZIP bytes | 298337 |
| Members | 145 |
| Integrity | `testzip` OK |

## Measured state

| Item | Result |
|---|---|
| R8 oracle | 76 checks, 76 PASS, 0 FAIL (`benchmark/results/R8_ORACLE.log`) |
| Negative control on originals | O1–O9 (`R8_ORIG_NEGATIVE_CONTROL.log`) |
| Baseline counterproof on the R7 sources | 23 checks, 15 PASS, 8 FAIL |
| Originals | 11/11 byte-identical (8 sources, shim, README, binding) |
| Mutants | 20 total, 13 killed, 5 survived, 2 not materialised |
| Own errors | F84–F90, of which 6 SELF_REFUTED |

## Not run

- APK VC29 (identity `4a1cdfbb…`, 23225523 B) is not available: signature, DEX and Android runtime NOT_RUN.
- 6 source gaps (`MetadataReceiptLogic`, `R45EvidenceLayerAdapters`, `ScientificImuStopDeadlineGate`, `ScientificImuSampleLedger`, `ScientificImuDeadlineCallbackPolicy`, `ScientificImuDeadlineAbort`) replaced by typed substitutes; findings are substitute-dependent.
- 30 of 32 R8 challenges not adjudicated; 31 of 40 AH assumptions NOT_RUN.

No gate is closed. A green oracle is a measurement of my own sources against my own checks, not a release signal.
