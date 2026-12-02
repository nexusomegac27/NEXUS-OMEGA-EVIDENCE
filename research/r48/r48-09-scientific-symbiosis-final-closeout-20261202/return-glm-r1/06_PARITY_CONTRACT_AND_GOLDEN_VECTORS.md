# R48-09 Parity Contract und Golden Vectors, Lane GLM R1

## Contract-Felder (aus 07_FINAL_RETURN_AND_PARITY_CONTRACT.json, SHA 887b992b...)

19 mobile_required-Felder: module_id, applicability, release_id, source_commit, contract_sha256, schema_version, algorithm_version, config_sha256, build_sha256, installed_identity, device_os_abi, sensor_capability, golden_fixture_sha256, tolerance_contract, sync_state, migration_receipt, rollback_receipt, actual_scope, status.

8 critical_noncompensable: L0_UNCHANGED, EVENT_IDENTITY_PRESERVED, NO_UNAUTHORIZED_EFFECT, CURRENT_READBACK, NO_SECRET_DISCLOSURE, NO_SIMULATED_AS_OBSERVED, NO_FALSE_PARITY, NO_SELF_CERTIFIED_FINAL (CL04 verifiziert Nichtkompensation).

## Golden Vectors (eingefroren)

| Vector | Eingabe | Erwartung | Toleranz | Status |
| --- | --- | --- | --- | --- |
| GV-NIS-1 | t=42, z=1.0, Referenz 0 | NIS 3.2 | 1e-9 | REPLAY_MATCH (MP07) |
| GV-COV-1 | sigma=1, rho=0.9, z=1.959963984540054 | Deckung 0.8449468426293338 | 1e-9 | MATCH (IJ03, PB02, W21) |
| GV-EVT-1 | dev/1+dev/2, payload b'0' | 2 Ereignisse erhalten im Fix; Defekt: 1 | exakt | Reproduziert (MP02, W18) |
| GV-SYNC-1 | capture b'a', ACK lost, Bytes 'changed' | REPLAY + Outbox 0 + readback changed | exakt | Reproduziert (MP04, W19) |
| GV-DUR-1 | s/1 commit, reopen, s/2 rollback | nur s/1 Event+Outbox | exakt | Emulation PASS (MP05, W20) |
| GV-VER-1 | Version alg-9.0.1 gegen Fixture alg-9.0.0 | VERSION_MISMATCH_REJECTED | exakt | PASS (MP07) |

Versionsabweisung und eingefrorene Toleranz sind verbindlich; jede Neujustierung waere ein Verstoß gegen den Parity-Contract.
