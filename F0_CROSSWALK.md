# F0 CROSSWALK — original system gates and criteria

Per order section 2 (F) and the inherited R7 gate scope
(`inherited_R7/05_ORIGINAL_GATE_SCOPE.json`): all twelve original system gates remain
separate and OPEN. The original F0 criterion references (`criterion_ref`) are `null` in
the inherited gate scope — the original criterion sources are in authorized operator
custody and were NOT supplied with the R8 order package. Per order section 0: no invented
thresholds; missing locators are declared SOURCE_GAP.

| Gate | Status | criterion_ref | Expert disposition |
|---|---|---|---|
| BUILD | OPEN | null (SOURCE_GAP) | Host JVM build executed twice, byte-identical (D01); Android Gradle build NOT run (toolchain gap). Supplemental contract only. |
| APK | OPEN | null (SOURCE_GAP) | No APK built, no VC29 APK rebuilt; identity 4a1cdfbb…63159 recorded as reference. |
| PIXEL | OPEN | null (SOURCE_GAP) | Synthetic PIXEL-shaped corpus through the full host chain (D27); historical W=1 ns used as replay oracle only. |
| OPPO | OPEN | null (SOURCE_GAP) | Synthetic OPPO-shaped corpus through the full host chain (D27); historical W=1497686147 ns NOT used as production parameter. |
| IMU | OPEN | null (SOURCE_GAP) | 50-byte legacy codec fully validated; NXF1 typed SOURCE_GAP adapter; no fusion claims. |
| CALIB | OPEN | null (SOURCE_GAP) | Digital solver qualification vs pre-registered SVD (D29/D30); NO adoption, no physical calibration claim. |
| TIME | OPEN | null (SOURCE_GAP) | Window/drain/cutoff/watchdog semantics executed (D21–D23, C06–C10) on host model. |
| DIAG | OPEN | null (SOURCE_GAP) | NIS/fusion diagnostics untouched; no new DIAG claims. |
| STORE | OPEN | null (SOURCE_GAP) | Store contract executed incl. crashes, busy classes, reconciliation (D06–D20, C15–C20). |
| EXPORT | OPEN | null (SOURCE_GAP) | Not exercised this revision; no export surface changed. |
| OFFLINE | OPEN | null (SOURCE_GAP) | Candidate runs fully offline; manifest/caller checks NOT performed (app sources absent). |
| RECOVERY | OPEN | null (SOURCE_GAP) | Crash/reopen/reconcile/migration/rollback executed at host level (D19/D20/D31, C24). |

Claim discipline: PASS verdicts in this return refer to the SUPPLEMENTAL synthetic
contracts (R8-D, R7-C) executed by this candidate on the host layer. They do NOT close
any original gate, do NOT assert IR2/IR3 PASS on app level, and do NOT replace F0.
