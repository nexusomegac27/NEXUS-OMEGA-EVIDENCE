# F0_CROSSWALK — R52_2_8 · Revision r0

Die zwölf originalen Systemgates (BUILD/APK/PIXEL/OPPO/IMU/CALIB/TIME/DIAG/STORE/EXPORT/OFFLINE/RECOVERY) bleiben **getrennt OPEN**, bis ein original belegter Abnahmenachweis vorliegt. Original-F0-Kriterien erfordern Locator + Hash; beide sind ohne autorisierte Custody nicht belegbar. Es werden keine neuen Schwellen als originale ausgegeben. R8-D01–D32 sind synthetische Zusatzprüfungen und **keine** originalen F0-Kriterien.

| Gate | Status | Original-F0-Locator | Hash | Befund dieses Gutachters (host-seitig, beschreibend) |
|---|---|---|---|---|
| BUILD | OPEN | null / SOURCE_GAP | null | Kandidat kompiliert clean mit gepinnter JVM-Toolchain (R8-D01, zwei byte-identische Clean Builds); App-Gradle/APK-Build nicht ausführbar (VC29-Originale SOURCE_GAP) |
| APK | OPEN | null / SOURCE_GAP | null | APK 23225523 B / `4a1cdfbb…c14a63159` (VC29) ist Referenz, keine neue Berechtigung; kein APK-Install, kein Gerät |
| PIXEL | OPEN | null / SOURCE_GAP | null | nicht prüfbar ohne Gerät |
| OPPO | OPEN | null / SOURCE_GAP | null | nicht prüfbar ohne Gerät |
| IMU | OPEN | null / SOURCE_GAP | null | Sensorpfad auf Host durch deterministische SimClock/ACK-Modelle ersetzt (D21/D22, C08/C09); echter SensorManager-Thread nicht ausführbar (C21-Limitation) |
| CALIB | OPEN | null / SOURCE_GAP | null | Host-Numerik vollständig geprüft (D29/D30, C22/C23); **keine** Kalibrierungs-Adoption, keine neue physische Behauptung |
| TIME | OPEN | null / SOURCE_GAP | null | Ereignisfenster/drain-cutoff/watchdog auf Host-Modell geprüft (D21–D23, C06/C09/C10); lokale Zeitdomäne der App nicht belegt |
| DIAG | OPEN | null / SOURCE_GAP | null | Original Manifest/Callers nicht verfügbar (SOURCE_GAP) |
| STORE | OPEN | null / SOURCE_GAP | null | Host-Referenzpfad DELETE+FULL vollständig geprüft inkl. Crash-Proben, Migration/Rollback auf Kopien; produktiver Store/gerätespezifisches Verhalten OPEN |
| EXPORT | OPEN | null / SOURCE_GAP | null | export/caller checks ohne Originale nicht prüfbar |
| OFFLINE | OPEN | null / SOURCE_GAP | null | Kandidat ist offline (keine Netz-I/O); funktionaler Offline-Nachweis der App nicht belegbar |
| RECOVERY | OPEN | null / SOURCE_GAP | null | Adoption aus durablem Zustand + Migration/Rollback auf Kopien ausgeführt (C24, D31); Produktions-Wiederherstellungspfad OPEN |

**Fazit:** `original_system_gates = OPEN` (unverändert). Kein Gate wird durch diesen Return kaschiiert oder vorgezogen. F2 bleibt HOLD, TYPE_C LOCKED, IR6 ausstehend (AXIOM).
