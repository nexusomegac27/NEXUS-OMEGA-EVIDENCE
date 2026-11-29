# R47-01 GLM R1 â SEALED FIRST FINDINGS (First Seal vor Peer-Review)

OBJECT=R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0
LANE=GLM (externer Gutachter, unabhÃ¤ngige Lane)
DATE=2026-11-29 (lokale Zeit, nicht extern attestiert)
PEER_EXPOSURE_AT_SEAL=NONE (keine Peer-RÃ¼ckgabe zu R47-01 eingesehen; offene PR-Liste Custody-Repo geprÃ¼ft, Ã¤ltester offener Entwurf R40)
FIRST_SEAL_BEFORE_PEER_REVIEW=true

## Bindungen (gÃ¼ltig fÃ¼r den gesamten Weiteren Verlauf)

- Preregistration 02_PREREGISTRATION.md SHA-256 = 17704e15780fd78011d5843243442e0d96d517bede6971f884af67d59c64161b (FROZEN, nach diesem Siegel nicht mehr Ã¤nderbar; Korrekturen ausschlieÃlich append-only)
- Self-Disclosure 00_SELF_DISCLOSURE.md SHA-256 = ca5d17923c756289731a4390d8c49b394cfb4783433526ff104edbc9095a0b3f
- Order-ZIP SHA-256 = dfa6900b6599466f082fb9e17fd95f3e2ac402b20d54e264d9f9abf1a7c14d96 (Sidecar MATCH, 9/9 CRC OK, eigener Parser + eigene SHA-256-Implementierung)
- Parent R46 Physical Return SHA-256 = c0691c7fe6c290e941259b422ea1e96ba69ad6969cfe7c7ad16a64c7cb86c6c3 (974484 B)
- R47 Manifest V0 SHA-256 = ad045baa3620cd260f9ebdbe59b4d14abe0b18a0deca38106b8a9705a2a5378d (unverÃ¤ndert)

## Kernbefunde (First Seal, alle C1_DESCRIPTIVE_ONLY)

F-01 (BYTE_VERIFIED): Alle vier Anker (Order-ZIP, Order, Navigation, Entry-Adjudication, Manifest) unabhÃ¤ngig reproduziert; 9/9 Mitglieder SHA-MATCH; doppelte BinÃ¤rziehung (md5 beider Fetches identisch).

F-02 (COMPUTATIONAL_REPRODUCTION): 36/36 Prereg-Witnesses PASS nach D-06-Runner-Reparatur; Akzeptanz ALL_PREREG_CHECKS_PASS. ErstausfÃ¼hrung 33/36 (W-B6, W-B8, W-E1); Ursachen waren Runner-Fixture-Defekte (Einheiten-Mismatch ms vs. s in der Wall-Clock-Shift-Erkennung; fehlendes innovation_evidence-Feld im GÃ¼ltig-NIS-Fixture), KEINE Prereg-Abweichung. Prereg unverÃ¤ndert.

F-03 (DESCRIPTIVE, Hauptbefund B): Die vier GYRO-LÃ¼cken liegen bei 0.7985 s mit relativer Abweichung â¤ 7.3e-5 vom 80-fachen der Median-Cadence â ein deterministisches 80-Sample-GranularitÃ¤tsmuster (Hypothese, z. B. HAL/FIFO-Batching mit ~80-Sample-Burst; Ursache NICHT etabliert, Alternativen offen).

F-04 (DESCRIPTIVE, B): GYRO-Verluste sind NICHT auf die vier groÃen LÃ¼cken beschrÃ¤nkt. Restdefizite nach Abzug der 80Ãdt-LÃ¼cken: S01 100.2, S02 38.0, S03 36.2 Ereignisse â untere Schranke von 26/10/10 weiteren Sub-Threshold-LÃ¼cken je Session. ACC ist bzgl. Median-Cadence vollstÃ¤ndig (Defizite â¤ 0.26 Ereignisse). Ohne Sequenznummern sind das Schranken, keine imputierten Verlustzahlen.

F-05 (DESCRIPTIVE, B): Drei getrennte Estimanden: (i) Fenster-Trunkierung (54.42 % der geplanten 360 s; alle drei Sessions enden 32.97/87.20/43.98 s vor der Deadline, Siegel APP_UI/STOPPING, STOP-Ursache OFFEN), (ii) interne LÃ¼cken (nur GYRO), (iii) effektive Rate (ACC ~100.183 Hz konstant, GYRO 96.27/96.58/99.71 Hz session-abhÃ¤ngig). Diese dÃ¼rfen nicht zu einem "Verlust"-Sammelwert verrechnet werden (do_not_sum=true).

F-06 (DESCRIPTIVE, C): ACC-Z lag-1 Pearson 0.8922/0.8640/0.1458 â extreme Session-HeterogenitÃ¤t; ESS-korrigierte SE-Inflation 4.19/3.70/1.16 (AR(1)-Annahme). Naive SE ist unter Autokorrelation ungÃ¼ltig; Monte-Carlo-Fixture W-E3 (Ï=0.9, n=1000, 2000 Reps, Seed 47011): empirische SE 4.24Ã naive SE.

F-07 (DESCRIPTIVE, C): Zweite-Moment-IdentitÃ¤t sdÂ² = trace + n/(nâ1)Â·(|Î¼|Â²âmeanÂ²) Ã¼ber alle sechs Streams mit maximalem Relativresiduum 4.08e-10 â interne Konsistenz der gelieferten Aggregate bestÃ¤tigt. Alle sechs Kovarianzmatrizen SPD; Konditionszahlen 1.85â10.44.

F-08 (BOUND, E): NIS/NEES = NOT_COMPUTED, physical_Q_R = NOT_ESTABLISHED; NIS-Vorbedingungs-Semantik (negativ â INVALID, fehlende InnovationEvidence â INVALID, NEES ohne unabhÃ¤ngige Wahrheit â NOT_COMPUTED) als Regression gebunden; Q00-Modell-Orakel (Theta- vs. q_c00-Zero-Modell, Ratio 30001) dÃ¼rfen nicht zu einem Wert verschmolzen werden.

F-09 (REPORTED/DESIGN, D): R47-OBS-0001 (Operator-Bewegung im Raum, OPPO still) bleibt OPERATOR_ATTESTATION ohne kausale Zuschreibung; sieben Falsifikator-Kontrollen designiert, keine physische AusfÃ¼hrung.

F-10 (SOURCE, F): 9/12 Suchanfragen, 6/20 PrimÃ¤robjekte, 0 Retries. Materielle Deltas: JCGM GUMsuite:2026 Mehrteil-Reorganisation; arXiv 2512.18508 (NIS-Gating-Kontraktion, relevant R47-06); SensorEvent.firstEventAfterDiscontinuity als LÃ¼cken-Diskriminator. BodyTwin V8.4.5 unverÃ¤ndert â NO_MATERIAL_DELTA. HAC-DANIS (arXiv:2611.03477) bleibt QUARANTINE.

## Grenzen des ersten Siegels

- RAW_REPLAY = NOT_RUN/SOURCE_GAP (privates L0 wurde nicht offengelegt); Aggregate-Analyse ist rechnerische PrÃ¼fung, keine physische Replikation.
- 06_REFERENCE_REPLAY.py NOT_RUN (NumPy und autorisierte private Parent-Bytes nicht verfÃ¼gbar).
- Wall-Zeit ist keine kalibrierte Beobachtungszeit; keine absolute Genauigkeit; Claim-Ceiling C1_DESCRIPTIVE_ONLY; formal_credit NONE.

Korrekturen nach diesem Siegel: ausschlieÃlich append-only (siehe 10_INTERACTION_LEARNING_LEDGER.json SC-EintrÃ¤ge).

NEXUS Î© OMEGA
