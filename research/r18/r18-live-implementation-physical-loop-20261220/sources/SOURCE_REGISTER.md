# R18 Primary Source Register

Access baseline: 2026-12-20. Primary and official sources only.

1. Android Developers — Sensors Overview. Sampling delays are requests; actual sampling behavior must be measured from event timestamps.  
   https://developer.android.com/develop/sensors-and-location/sensors/sensors_overview
2. Android Developers — `SensorEvent`. Sensor timestamps and accuracy fields must be retained as measurement metadata.  
   https://developer.android.com/reference/android/hardware/SensorEvent
3. Android Developers — Foreground service changes through Android 16. Owner startup and lifecycle must comply with current foreground/background restrictions.  
   https://developer.android.com/develop/background-work/services/fgs/changes
4. Android Developers — ADB. Wireless transport identity is observed per session; pairing credentials are not research artifacts.  
   https://developer.android.com/tools/adb
5. Git — Partial Clone and Sparse Checkout. These provide targeted source retrieval without carrying historical binary archives.  
   https://git-scm.com/docs/partial-clone  
   https://git-scm.com/docs/git-sparse-checkout
6. GitHub Docs — Artifact Attestations and build provenance. Attestations bind workflow provenance and must be verified; they do not prove scientific validity.  
   https://docs.github.com/en/actions/concepts/security/artifact-attestations  
   https://docs.github.com/actions/security-for-github-actions/using-artifact-attestations/using-artifact-attestations-to-establish-provenance-for-builds
7. BIPM/JCGM — GUM suite, JCGM 100:2008 and 2026 nonlinearity amendment.  
   https://www.bipm.org/en/committees/jc/jcgm/publications

## Bound NEXUS OMEGA parent

- R17 final merge: `7bf7a343caf589754de2fada61141afae1082a50`.
- R17 final adjudication SHA-256: `90b97e9e1e8922324733c816c67c0f1d57455493cc9c9c4a41fda0a704afc459`.
- R17 machine return SHA-256: `699a8d6367a6d31ba5a59365b7fcb95aef339546f0efa23645550ef7aed2707b`.

