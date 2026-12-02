# 12 PLATFORM PARITY RELEASE CONTRACT (R48-08, SMARTPHONE_PARITY_REQUIRED_V1)

## Release-Identitaeten

- release_id: R48-08-GLM-R1, Kohort: R48-08-COHORT-1
- source_commit: 1c3673c91459afe94c579a409bf9c32a53da7fad (Order), Return-Kanal: NEXUS-OMEGA-EVIDENCE (Draft-PR, wie PR505)
- schema_version: 2 (alle 11 aktiven Komponenten), algorithm_version: r8.0.0
- config_sha256: je Komponente deterministisch (cfg:<modul>), Versionsvektor vollstaendig (IN07)
- build_sha256/installed_identity/replay_fixture_sha256: Platzhalterfelder im Receipt-Schema; belegt erst mit Build/Geraet (DESIGN_ONLY bis dahin)

## Kohort- und Blockregeln

- Alle 11 aktiven Komponenten (CORE, NF, VIS, ADGM, EMB, IOSO, NORTHSTAR, DREAM, HARVEST, IAP, BODYTWIN) sind im selben Release-Kohort inkl. mobiler Funktionen (MP08).
- Komponenten ausserhalb des Kohorts werden gezielt blockiert (TARGETED), nicht global.
- Versions-Konflikt (gleiche release_id, verschiedene config_sha256): wissenschaftliche Vergleiche blockiert, Rohdatensammlung weiter erlaubt (MP04).

## Sync-Vertrag

- sync_state: CLEAN | BACKLOG | STALE | OFFLINE | UNKNOWN (MP05); UI zeigt Provenienz (observed vs simulated) und Backlog sichtbar.
- Empfaengervertrag (X17-Kern): APPLIED / REPLAY / CONFLICT; Effects-Zaehler ist Invariante bei Wiederholung und Konflikt (SY01-SY03, W17).
- Verlorenes ACK: Retry -> REPLAY ohne Doppelwirkung; aktueller Readback (Digest) verifiziert Zustand (SY04).
- Kausale Sequenz je device/boot/session; physische Upload-Zeiten veraendern die kausale Ordnung nicht; abgelaufene Konfiguration: DENIED_STALE_CONFIG (SY08).
- Luecken (Out-of-Order, partielle Batches, Rate-Limit-Verlust) werden registriert, nie stillschweigend geschlossen (SY05, SM03).

## Migration und Rollback

- Migration v1->v2 bewahrt alle Original-Bytes; Rollback ist byteidentisch (SY07).
- Destruktive Fallback-Migrationen sind verboten und wuerden als Byteverlust sichtbar (hash-Differenz).
- IAP-Rollback als Receipt; DREAM/BODYTWIN-Rollback session-scoped (Registry in 05).

## Geraeteevidenz (offen)

- Emulator-Pass kann nicht auf PHYSICAL_DEVICE_PASS gehoben werden (MP07).
- Autorisierte Kandidaten (OPPO-CPH2219, PIXEL-9A) bleiben DESIGN_ONLY bis Operator-Autorisierung; physischer Stand NOT_EXECUTED (NOT_RUN_RESOURCE).
- Parity-Receipts mit 18 Pflichtfeldern sind das Format fuer jede kuenftige Geraete-Evidenz (CL05, Beispiele in 06).
