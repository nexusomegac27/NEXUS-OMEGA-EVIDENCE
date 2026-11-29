# R47-01 GLM R1 â Capture-Time-Falsifikation (Hypothesen, Diskriminatoren, tatsÃ¤chliche Berechnungen)

OBJECT=R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0 Â· DATE=2026-11-29 Â· LANE=GLM_R1 Â· CEILING=C1_DESCRIPTIVE_ONLY

## 0. Getrennte Estimanden (nicht verrechenbar, do_not_sum=true)

1. **Fenster-Trunkierung**: geplante 120 s/Session vs. ACC-Spannen 87.041068502/32.830012558/76.040890434 s (gesamt 195.911971494 s = 54.42 %). Alle drei Sessions enden 32.970137613/87.195844502/43.980033228 s vor der Deadline. Siegel APP_UI/STOPPING in allen drei; STOP-Ursache OFFEN; kein unabhÃ¤ngiger Watchdog-Beleg.
2. **Interne LÃ¼cken**: nur GYRO betroffen â vier LÃ¼cken ~0.7985 s (3 in S01, 1 in S02); ACC hat keine LÃ¼cke > 5ÃMedian.
3. **Effektive Rate**: ACC 100.183/100.183/100.183 Hz (konstant), GYRO 96.272/96.577/99.709 Hz (session-abhÃ¤ngig). Event-Span-Definition (nâ1)/(lastâfirst); die Nullraten des inneren Manifests sind ein Defekt, keine Messung.

## 1. Hypothesen mit Diskriminatoren und Falsifikatoren

**H1 â Vorzeitiger manuell/APP initiierter Stopp (Trunkierung)**
Beobachtung: alle drei Siegel APP_UI/STOPPING; letzte Sensorereignisse deutlich vor Deadline.
Diskriminator: Lifecycle-/Service-Logs (onStop/onTaskRemoved), Timestamps des UI-Stop vs. letztem Event, unabhÃ¤ngiger Watchdog.
Falsifikator: Belege zeigen Service-Abbruch durch System (Power-/Thermal-Kill) statt UI-Stopp, oder letzte Events NACH Deadline.
Status: H1 unverifiziert (REPORTED_DEVICE_SEAL nur); Trunkierung selbst ist BYTE/COMPUTATIONAL verifiziert.

**H2 â HAL/FIFO-Batching mit ~80-Sample-Burst (LÃ¼cken)**
Beobachtung: vier GYRO-LÃ¼cken mit max. Relativabweichung 7.29e-5 vom 80-fachen der jeweiligen Median-Cadence (80Ãdt_S01=0.7985208 s, S02=0.79853336 s). Deterministisches Muster.
Diskriminator: `SensorEvent.firstEventAfterDiscontinuity` / SensorEvent-Flags je Ereignis; Sequenznummern; Empfangs- vs. Event-Timestamps (receive/queue/flush).
Falsifikator: LÃ¼cken, die NICHT bei 80Ãdt liegen, oder firstEventAfterDiscontinuity-Flags ohne 80er-GranularitÃ¤t.
Status: HYPOTHESIS (Muster deterministisch beobachtet, Ursache nicht etabliert). Runner W-B3; Gegenbeispiel-Fixtures W-B8 (gleiche Median-Rate mit einer langen LÃ¼cke fÃ¤lschlich "raten-ok" etc.) gefangen.

**H3 â Sub-Threshold-Verluste jenseits der groÃen LÃ¼cken (GYRO)**
Beobachtung: Restdefizite nach 80Ãdt-Abzug 100.2/38.0/36.2 Ereignisse (S01/S02/S03) â untere Schranke von 26/10/10 weiteren LÃ¼cken < 5ÃMedian. ACC vollstÃ¤ndig (Defizit â¤ 0.26 â Rundung).
Diskriminator: Sequenznummern oder VerlustzÃ¤hler (queue/drop) im Wire-Format.
Falsifikator: Sequenznummern lÃ¼ckenlos 1..n (dann wÃ¤re die Rate-Konvention anders zu deuten).
Status: DESCRIPTIVE_SCHRANKE â keine imputierten Verlustzahlen ohne Sequenz (W-B4).

**H4 â Session-abhÃ¤ngige GYRO-Rate (Konfiguration/Scheduling/Power)**
Beobachtung: GYRO 96.27/96.58/99.71 Hz bei konstanter ACC-Rate; S03 ohne groÃe LÃ¼cken und mit dt_max 0.0299 s.
Diskriminator: Sensorkonfiguration je Session (reporting mode, MICs), Power-Manager-/Thermal-Zustand, App-Version-Wechsel.
Falsifikator: identische Konfiguration + reproduzierbare Ratendifferenz Ã¼ber Wiederholungen.
Status: OFFEN (PlausibilitÃ¤tsliste der Order: HAL/FIFO, Sensorconfig, Scheduling, Power, App-Queue/Lifecycle, Writer, Clock-Mapping, ausgelassene Samples â keine etabliert).

**H5 â Clock-Mapping/Serialisierung (kein Clock-Reset)**
Beobachtung: merged_backward 82/28/62 im gemergten File bei 0 Duplikaten/0 RÃ¼ckwÃ¤rtsschritten je Stream â Serialisierungs-/Ankunftsordnung, kein Uhrensprung. wall_delta 2..1889 ms unkaliert.
Diskriminator: boot ID, t_elapsed_ns vs. wall_unix_ms Mapping-Beleg, Replayed-Replay mit stabiler Tie-Rule (t_elapsed_ns, stream_family, sequence) und begrenzter Out-of-Sequence-Politik.
Falsifikator: per-stream backward > 0 oder ungebundene Displacement-BetrÃ¤ge.
Status: DESCRIPTIVE verifiziert (W-B5, W-B6; Shift-Fixture +5000 ms erkannt, D-06-repariert).

**H6 â ENV/Operator-Kopplung als Zeit-VerfÃ¤lschung (negativ-geprÃ¼ft)**
Beobachtung: R47-OBS-0001 (Operator-Bewegung, Zeit unbekannt). Keine Zuordnung von Sessions/LÃ¼cken zu Bewegung vorgenommen.
Diskriminator/Falsifikator: siehe 7 Kontrollen in 04 (W-D2); Nullmodell SESSION_STATISTICS_EXCHANGEABLE_UNDER_H0_NO_COUPLING (W-D3).
Status: DESIGN_ONLY â keine physische AusfÃ¼hrung in R47-01.

## 2. TatsÃ¤chlich ausgefÃ¼hrte Berechnungen (Scope)

EXECUTED (COMPUTATIONAL_REPRODUCTION/EXECUTED_SYNTHETIC): Trunkierungsquote, Deadline-Residuen, Event-Span-Raten, Median-Cadence-Vergleiche, 80Ãdt-LÃ¼ckenanalyse (W-B3), Defizit-Schranken (W-B4), Merged-Ordering-Fixture (W-B5), Wall-Clock-Shift-Fixture (W-B6/W-B8), STOP-Siegel-PrÃ¼fung inkl. static-True-Witness (W-B7/W-B8).
NOT_RUN/SOURCE_GAP: Rohdaten-Replay (RAW_REPLAY=NOT_RUN), 06_REFERENCE_REPLAY.py (D-03), physische Kontrollen (H1/H6).

## 3. Minimaler zukÃ¼nftiger Messzusatz (nur Design, keine AusfÃ¼hrung)

Zeitstempel + receive/queue/flush/sequence, Lifecycle-/Stop-Trigger, Power-/Thermal-Status, App-Version â mit minimalem Overhead; kein automatischer Retry, keine neue Erfassung in R47-01.

NEXUS Î© OMEGA
