# R47-01 GLM R1 â Source Register (PrimÃ¤robjekte, Abrufdatum 2026-11-29)

OBJECT=R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0 Â· LANE=GLM_R1
Budget: 9/12 Suchanfragen, 6/20 PrimÃ¤robjekte, 0/2 Retries. Startanker P01âP05 aus 05_SOURCE_REGISTER.md (Order) Ã¼bernommen, nicht als Zertifizierung gezÃ¤hlt.

## Direkt inspizierte PrimÃ¤robjekte (dieser Runde)

| ID | Quelle | Abruf | Klasse | Disposition |
|----|--------|-------|--------|-------------|
| S-01 | https://developer.android.com/reference/android/hardware/SensorEvent | 2026-11-29 | REPORTED (offizielle Android-Dokumentation) | AKTIV â `firstEventAfterDiscontinuity` als LÃ¼cken-Diskriminator fÃ¼r R47-02 (T-01); Ereigniszeit vs. Wanduhr-Semantik stÃ¼tzt H5 |
| S-02 | https://source.android.com/docs/core/interaction/sensors/batching | 2026-11-29 | REPORTED (AOSP) | AKTIV â Batching/FIFO-Mechanik konsistent mit H2 (80-Sample-Burst), beweist aber keine Ursache |
| S-03 | https://www.bipm.org/en/committees/jc/jcgm/publications | 2026-11-29 | REPORTED (BIPM/JCGM) | AKTIV â MATERIELL: GUMsuite:2026 Mehrteil-Reorganisation (GUM-1:2023..GUM-5:2026); Unsicherheitsmethodik fÃ¼r R47-03/04 an neue Teilnummern binden |
| S-04 | https://arxiv.org/abs/2611.03477 | 2026-11-29 | REPORTED (Preprint) | QUARANTINE (unverÃ¤ndert) â HAC-DANIS bleibt unverifizierter Kandidat, keine Claim-StÃ¼tze |
| S-05 | https://www.nexus-mobile.de/bodytwin/ | 2026-11-29 | REPORTED (Hersteller) | NO_MATERIAL_DELTA â V8.4.5, last_verified 2026-09-12 unverÃ¤ndert; C1_DESCRIPTIVE_ONLY, Promotion FALSE |
| S-06 | https://arxiv.org/abs/2512.18508 | 2026-11-29 | REPORTED (Preprint) | AKTIV â MATERIELL: NIS-Gating-Kontraktion; als Input fÃ¼r R47-06 vorgemerkt, keine Promotion |

## Startanker aus der Order (nicht neu abgerufen, Geltung geprÃ¼ft)

- P01 Physical Parent Return SHA-256 c0691c7fe6c290e941259b422ea1e96ba69ad6969cfe7c7ad16a64c7cb86c6c3 (privat; RAW_REPLAY=NOT_RUN fÃ¼r Experten).
- P02 R46 Order commit a2329ee9e4d651b86c63d26f3676b47cf3fea8cb; private issue #42, Kommentar 7256516759.
- P03 R46-9 Order Ã¶ffentlich: NEXUS-OMEGA-EVIDENCE #488/#489, commit 24e4f0290543ec464074284736907731d30e103f; R47 Manifest V0 ad045baa3620cd260f9ebdbe59b4d14abe0b18a0deca38106b8a9705a2a5378d.
- P04 R46 Source Supplement 99d40ac981b6a5ca7722cceba12c1b4397d4ed1f4180da54a9ef2467e233c613 (privat, 33/33).
- P05 R47-OBS-0001 Operator-Attestation (keine physische Zeit-/Vibrationsreferenz).

## UnabhÃ¤ngigkeitsgruppen

- Familie ANDROID (S-01, S-02): gleiche Herausgeberfamilie, kein doppelter Beweis.
- Familie JCGM (S-03): Metrologie-PrimÃ¤rquelle.
- Familie ARXIV (S-04, S-06): Preprint-Familie; S-04 QUARANTINE, S-06 mit Vorbehalt.
- Familie HERSTELLER (S-05): Interessenskonflikt mÃ¶glich; nur deskriptiv.
- Keine Archive/Quellen doppelt als separate Experimente gezÃ¤hlt.

## Regeln eingehalten

Keine Quellensubstitution; keine Behauptung ohne abgerufene Version; HAC-DANIS nicht als akzeptierte Quelle behandelt; kein erzwungenes Novum: zwei materielle Deltas (S-03, S-06) + ein Diskriminator-Update (S-01) + ein explizites NO_MATERIAL_DELTA (S-05).

NEXUS Î© OMEGA
