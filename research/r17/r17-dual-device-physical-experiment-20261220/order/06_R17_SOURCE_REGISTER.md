# R17 Source Register

All external sources are primary or official technical sources. Accessed 2026-12-20.

1. Android Developers, `SensorEvent`: event timestamp is in nanoseconds; per-sensor timestamps should increase monotonically and share the `SystemClock.elapsedRealtimeNanos()` timebase.  
   https://developer.android.com/reference/android/hardware/SensorEvent
2. Android Developers, `SensorManager`: requested sampling period is a hint; events can arrive faster or slower, and reporting latency/FIFO behavior must be observed.  
   https://developer.android.com/reference/android/hardware/SensorManager
3. Android Developers, ADB Wi-Fi documentation and platform guidance: wireless debugging requires an explicitly enabled, paired device on the allowed network; runtime connection identity must be observed rather than assumed.  
   https://developer.android.com/tools/adb
4. Git documentation, Partial Clone: missing blobs can be demand-fetched, avoiding transfer of unrelated large objects.  
   https://git-scm.com/docs/partial-clone
5. Git documentation, Sparse Checkout: the working tree can contain only the selected source subset.  
   https://git-scm.com/docs/git-sparse-checkout
6. GitHub Docs, Artifact Attestations: attestations bind provenance to workflow/repository/commit and must be verified; they do not prove artifact safety or scientific truth.  
   https://docs.github.com/en/actions/concepts/security/artifact-attestations
7. GitHub Docs, Using Artifact Attestations: official generation and `gh attestation verify` procedure.  
   https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations
8. JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement.  
   https://www.bipm.org/en/committees/jc/jcgm/publications

## Project evidence bound by R16

- R16 verified return: 128,603 bytes, SHA-256 `196f00e82c025fb2d2fd526397a5ce1a91b4ed1d7150c6ddd083c284afeadfcd`.
- R52.2.14-R1 parent: 166,902,614 bytes, SHA-256 `5a31f90a78b8508e9b9285c4c9e46a4d621a3d83b32700a69237c122aa6ead14`; cold custody only.
- R15 start stack: 81,457 bytes, SHA-256 `c881b54fb636277af43bf990a3f273328b56c014e437c4b6e52f290faa626926`.
- R16 validation artifact: 13,514 bytes, SHA-256 `f677fad33413aadaf79bcc03d1ebdaddc16da4b1b95c1d3dcab64307c51a6ef8`.
- R16 hardening merge: `2507a1633c1f159295f2b245c5f3092460648ef6`.
- R16 closure merge: `22e56ded5f9250831f83fd049c8ea0ecf6300f83`.
