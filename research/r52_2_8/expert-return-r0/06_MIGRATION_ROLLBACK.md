# MIGRATION_ROLLBACK — R52_2_8 · Revision r0

## Vertrag (P0/G)

- Migration ausschließlich **auf Kopien**, nie produktiv; Datenbestandsvergleich vor/nach Migration; Rollback über ein tatsächlich erzeugtes Backup mit erprobtem Wiederherstellungspfad.
- V1-Legacy-Schema (`records(seq, blob)`, journal_mode=DELETE) → V2 (`batches`, `snapshot`, Trigger-Fences ergänzt; `records`-Schema der V1 bleibt unverändert lesbar).
- Kein `INSERT OR IGNORE` als Erfolg; keine stillen Reparaturen.

## Implementierung (`Support.Migration`, geprüft in R8-D31)

1. `createV1(path, recordBytes)`: erzeugt eine echte V1-Datenbank (Legacy-Tabelle, DELETE-Modus, ein Datensatz) als Test-Original.
2. `migrateV1toV2(dbFile)`: **Backup-Kopie** `*.db.backup` vor jedem Eingriff; danach additive Erzeugung von `batches`/`snapshot` (`CREATE TABLE IF NOT EXISTS`, `INSERT OR IGNORE` nur für die Snapshot-Genesis-Zeile `version=0`). Bestehende Datensätze werden nicht berührt.
3. `readInventory(dbFile)`: Bestandsvergleich als Liste `seq:sha256(blob)` über tatsächliche BLOB-Bytes (sortiert nach seq).
4. `rollbackToBackup(dbFile, backup)`: Bytegenaue Wiederherstellung aus dem Backup; danach erneuter Inventarvergleich.

## Beobachtetes Ergebnis (R8-D31, ACTUAL_EXECUTION)

- V1-Inventar == V2-Inventar nach Migration (datenbewahrend).
- `rollbackToBackup` stellt das V1-Inventar bytegenau wieder her.
- Kopplung mit ENOSPC-Pfad: früh committete Batches bleiben byte-exakt erhalten, Fehlbatch → typisiertes Ergebnis, Reconcile aus tatsächlichen Bytes, Wiederholung erfolgreich; erst danach Migration/Rollback auf Kopien im selben Test.

## Grenzen

- Produktive Migration (Gerät/App-Datenbank) nicht ausführbar — kein Geräte-/Produktionszugriff (Gate RECOVERY bleibt OPEN).
- V1-Originalschema ist aus dem Auftragstext rekonstruiertes Minimalmodell (Legacy-Tabelle); exaktes VC29-Schema SOURCE_GAP → produktive Migration erst nach Custody-Übergabe.
- Rollback ist dateibasiert (Backup-Restore), keine SQLite-WAL- oder VACUUM-Interaktion; WAL nur nach begründeter Engine-/Konfigurationsprüfung (hier nicht verwendet).
