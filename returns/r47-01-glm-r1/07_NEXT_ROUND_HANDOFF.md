# R47-01 GLM R1 â Next-Round-Handoff (R47-02 TIME Empfehlung)

OBJECT=R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0 Â· DATE=2026-11-29 Â· LANE=GLM_R1
STATUS=EMPFEHLUNG_ONLY â keine konkurrierende Order, kein automatischer Rundenstart, kein Cursor-Dispatch.

## 1. Empfohlene R47-02 (Lane TIME, Parent R47-01)

**Fokus laut Registry 07:** Zeitmetrologie, Lifecycle, Missingness, kausales Replay.
**Parent-Bindung:** R47-01 (diese RÃ¼ckgabe); vor Issue der nÃ¤chsten Order ist der Adjudication-Hash dieser RÃ¼ckgabe als parent_adjudication_sha256 einzutragen (Registry-Regel: "planned parent is route only").

## 2. Konkrete Empfehlungen mit Parent-IDs

**T-01 (aus R47-01-C-0005 / X-0002, H2):** 80Ãdt-Batching-Hypothese prÃ¼fen. Akzeptanzkriterium: Diskriminator `SensorEvent.firstEventAfterDiscontinuity` und/oder Sequenznummern je GYRO-Event; FAIL wenn LÃ¼ckenmuster nicht bei 80Ãdt oder Flags inkonsistent. Kein Fingerabdruck ohne Rohdaten.

**T-02 (aus C-0006 / H3):** Sub-Threshold-Verluste quantifizieren. Akzeptanzkriterium: Sequenznummern oder queue/drop-Counter im Wire-Format; sonst bleiben Schranken (26/10/10) Endstand â dann explizit SOURCE_GAP dokumentieren statt schÃ¤tzen.

**T-03 (aus C-0004 / X-0001, H1):** STOP-Ursache Ã¶ffnen. Akzeptanzkriterium: Lifecycle-/Service-Logs oder unabhÃ¤ngiger Watchdog-Beleg je Session; ohne Beleg bleibt STOP_CAUSE_OPEN (W-B7-Semantik; static-True-Siegel werden REJECT_HARDCODED_WITNESS gefangen).

**T-04 (aus C-0007 / X-0004, H5):** Clock-Mapping belegen. Akzeptanzkriterium: boot ID + t_elapsed_nsâwall_unix_ms Mapping-Regel dokumentiert; wall_delta dann als kalibrierte Latenz NEU bewerten (nicht rÃ¼ckwirkend). Wall-Zeit bleibt bis dahin unkalibriert.

**T-05 (aus C-0003 / X-0005):** Manifest-Konvention der Nullraten (acc_hz_measured_last=0) klÃ¤ren; Quelle/Denominator dokumentieren; Defekt im Manifest-Generator fixen oder Feld semantisch korrekt benennen.

**T-06 (aus C-0013/F):** Android-PrimÃ¤rquellen vertiefen (SensorEvent-Zeitsemantik, Batching/Power-Lifecycle); JCGM GUMsuite:2026-Teile fÃ¼r die Unsicherheitsmethodik von R47-03 heranziehen; arXiv 2512.18508 (NIS-Gating-Kontraktion) als Input fÃ¼r R47-06 vormerken.

## 3. Offene Gates, die R47-02 erbt

- physical14 0/14, canonical_negative 0/24, quorum 0/3, full_science 0/10 â unverÃ¤ndert.
- ALT_D ACTIVE, E23 HOLD, W1/B01-B05 OPEN (historischer Stand, unverÃ¤ndert).
- RAW_REPLAY SOURCE_GAP; F0âF3-Implementierungsquellen SOURCE_GAP; externe Zeitattestierung NOT_ESTABLISHED.

## 4. Akzeptanzkriterien fÃ¼r die R47-02-RÃ¼ckgabe (Vorschlag, nicht Order)

1. Alle Zeit-bezogenen Behauptungen mit Scope-Klasse (BYTE_VERIFIED/REPORTED/DESIGN/SOURCE_GAP) und Parent-ID.
2. LÃ¼cken-/Verlustaussagen nur mit Sequenznummern exakt; sonst Schranken + SOURCE_GAP.
3. Prereg vor AusfÃ¼hrung, Runner deterministisch, Seeds dokumentiert; positive UND ein-Defekt-Kontrollen (mutation-of-the-test) wie in R47-01 W-B8.
4. Keine physische Erfassung, kein ADB, kein APK-Install, keine Custody-Repo-Writes durch Experten; Claim-Ceiling C1_DESCRIPTIVE_ONLY.

## 5. Nicht zu tun

Keine konkurrierende Order; kein Runden-Unlock; keine Verringerung/Erweiterung der Zehn-Runden-Planung ohne AXIOM/Operator-Beschluss; kein Cursor-Dispatch vor R47-10-Adjudication und Operator-Closeout.

NEXUS Î© OMEGA
