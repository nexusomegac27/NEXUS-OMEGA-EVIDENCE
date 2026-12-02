# 06 PARITY RETURN CONTRACT UND GOLDEN VECTORS (R48-08, SMARTPHONE_PARITY_REQUIRED_V1)

## 18 Pflichtfelder (exakt aus Order 05_PARITY_RETURN_CONTRACT.json)

release_id, source_commit, contract_sha256, schema_version, algorithm_version, config_sha256, target, build_sha256, installed_identity, device_os_abi, sensor_capability, replay_fixture_sha256, numeric_tolerance_contract, sync_state, migration_receipt, rollback_receipt, actual_test_scope, status

Erlaubte Status (7): DESIGN_ONLY, STATIC_PASS, LOCAL_SYNTHETIC_PASS, EMULATOR_PASS, PHYSICAL_DEVICE_PASS, BLOCKED, NOT_APPLICABLE_REVIEWED.

Validierer-Ergebnisse (CL05): 18 Felder und 7 Status exakt; 8 Beispiel-Receipts valide; ungueltiger Status wird abgelehnt; kein PHYSICAL_DEVICE_PASS ohne Geraet (Negativkontrolle bestanden).

## Beispiel-Receipts (LOCAL_SYNTHETIC_PASS / DESIGN_ONLY)

- NORTHSTAR: status=LOCAL_SYNTHETIC_PASS (synthetische X16-Rechnungen)
- BODYTWIN: status=DESIGN_ONLY (physische Geraete nicht autorisiert, BODYTWIN_VALIDATED=NO)
- ADGM, EMB, DREAM, HARVEST, IAP: status=LOCAL_SYNTHETIC_PASS
- CORE: status=DESIGN_ONLY (pure Komponente, kein Geraetestand behauptet)

## Golden Vectors (deterministisch, Seed 480801)

- 3 Fixtures GV-1..GV-3, kind=fusion_scalar, dtype=float64-decimal, je 8 Werte (Sechs-Dezimalstellen-Rundung), Meta: timebase=eventTime-ns-decimal, frame=device, label=simulated.
- Replay ist byteidentisch; Toleranzvertrag: numerisch abs 1e-9 (Metrik-fuer-Metrik deklariert), exakt fuer IDs/Strings/Meta.
- Negativkontrollen (MP02): Verzerrung +1e-6 wird erkannt (ausserhalb), +1e-12 liegt innerhalb (Dokumentation des Vertrags).

## Geraeteprofile (autorisierte Kandidaten, DESIGN_ONLY)

- OPPO-CPH2219 (Android 13, arm64-v8a, 5 Sensortypen) - receipt_status=DESIGN_ONLY
- PIXEL-9A (Android 15+, arm64-v8a, 6 Sensortypen) - receipt_status=DESIGN_ONLY

Vergleiche ohne vollstaendiges Profil werden abgelehnt (MP06). Emulator-Receipts koennen nicht auf PHYSICAL_DEVICE_PASS gehoben werden (MP07, Upgrade-Versuch abgelehnt). Physischer Stand: NOT_EXECUTED (NOT_RUN_RESOURCE).

## numeric_tolerance_contract

- float64-Werte: abs 1e-9 ( Fusion, NEES, NIS )
- int64-ns-Zeiten: exakt als Dezimalstring (kein Float-Alias, SM01)
- Entscheidungen (POS/NEG, ACCEPT/REJECT): exakt
- Kreuz-Target (BT07): identische Entscheidungen; Rundungsdifferenz 5e-13 unter Toleranz; echter Geraetevergleich bleibt DESIGN_ONLY
