# NEXUS Ω OMEGA — R52_2_8 EXPERT ACK (GLM · Version B · R0)

```text
OBJECT = NEXUS_OMEGA_R52_2_8_EXPERT_ACK
SELF_ID = GLM
MODEL = GLM (Z.ai), executed in a Linux sandbox container
SCOPE = FULL_A_G
ORDER_SHA256 = 1d7df93a8601f82e36d1b381bc019ea5f13036d46f6102765ef681389aaee2f6
ORDER_SOURCE = GitHub issue #523, pinned commit cc6b5497e3136556457ed38aaef93883eadb465e
              (order ZIP 55278 B downloaded from the pinned commit; SHA-256 MATCH;
               internal manifest 7/7 MATCH; ZIP CRC 8/8 PASS)
PRIVATE_EVIDENCE_RECEIPT = SOURCE_GAP
   (R52_2_7 private evidence f6bfc234...8f33e2, source capsule daa7172b...69a and
    historical T18 corpus NOT in expert custody this round; VC29 APK identity
    4a1cdfbb...63159 recorded as reference only)
CANDIDATE_COMMIT = sealed ZIP (RETURN_SHA256.txt; source manifest sha256 874864b1...d9)
CANDIDATE_BUILD_JAR_SHA256 = see build/build_identity.json (two clean builds byte-identical)
TOOLCHAIN = kotlinc-jvm 2.0.21; OpenJDK 21.0.13.1 (Debian); org.xerial:sqlite-jdbc 3.46.1.3
            (SQLite engine 3.46.1); Python 3.12.16 (oracle, libsqlite3 3.54.1)
INDEPENDENCE_AND_EXPOSURE = own version sealed before any cross-review; no other R8 return
   was read. Prior own-lineage R7 findings and the sealed R52_2_7 adjudication package were
   ingested as disclosed inputs. Fixture set, seeds, expected dispositions and tolerances
   were pre-registered (PREREGISTRATION.json) before the official probe run.
EXECUTION = JVM tests execute the actual proposed Kotlin production logic
   (com.nexusomega.r8.*); no separate Python model is tested. The independent Python
   oracle computes pre-registered expectations only.
RESULTS = R8-D01..D32: 31 PASS / 1 NOT_RUN (D28 T18, AXIOM-custody) / 0 FAIL
          R7-C01..C24: 24 PASS / 0 FAIL
          SOURCE_MUTATION: 10/10 mutants killed, 0 compile failures
          Engine cross-check (libsqlite3 3.54.1, independent of JDBC): COMMIT-BUSY leaves
          the transaction ACTIVE; failed COMMIT leaves a journal requiring recovery;
          statement ABORT != transaction rollback.
BLOCKERS = T18 raw corpus (AXIOM custody); VC29 original app sources (operator custody);
           NXF1 codec specification (SOURCE_GAP, typed adapter refuses); no device, no APK
           build toolchain (Android Gradle stack not in sandbox), no physical holdout.
CURSOR_ACTION = NONE
CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
NEXT = AXIOM_INDEPENDENT_FULL_VERSION_INTAKE
```

Governance acknowledged: R52 open; IR2/IR3 HOLD (self-assessment below); F2 HOLD;
TYPE_C LOCKED; DEVICE_IO NO; APK_INSTALL NO; CALIBRATION_ADOPT FALSE; R53_START NO;
no claim promotion; 12 original system gates remain OPEN; public issue comments carry
metadata only.

Self-assessed IR gates (expert view, NOT a claim of IR6):
IR0 PARTIAL (order/archive identities verified remotely; app originals not in custody)
IR1 MATERIAL_PROGRESS (R7 defect classes reproduced at host level and killed by repair)
IR2 PARTIAL (complete compilable Kotlin integration candidate on the host contract layer;
  original VC29 app-source binding remains a SOURCE_GAP adapter)
IR3 PARTIAL (coherent host chain incl. terminal contract; native Android callpath unbound)
IR4 PARTIAL (F0 criteria locators remain null → SOURCE_GAP, no invented thresholds)
IR5 PARTIAL (migration/rollback executed on copies; no production migration)
IR6 NOT_ASSESSED (reserved to AXIOM)
