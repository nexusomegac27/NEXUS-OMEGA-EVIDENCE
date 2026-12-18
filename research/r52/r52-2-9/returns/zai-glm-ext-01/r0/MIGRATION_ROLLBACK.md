# MIGRATION / ROLLBACK — Nachweis auf Kopien (R8-D31, R8 §5)

## 1. Migration auf Kopie (Schema v1 → v2)

Vorgehen (ausgeführt, Log: `evidence/harness_run.log`, Fall R8-D31):

1. v1-Datenbank mit 4 Records erzeugt (`records(id_key, bytes, digest)` — historisches
   Schema ohne v2-Infrastruktur).
2. **Kopie** der v1-Datei erzeugt (`d31mig.db`); das Original bleibt unberührt.
3. Öffnen der Kopie mit dem v2-Store (`NexusStore.open`) → v2-Tabellen (batches, frontier,
   terminal, header) werden auf der Kopie erzeugt; die v1-Records bleiben erhalten.
4. Datenbestandsvergleich: `SELECT COUNT(*) FROM records` auf der Kopie = 4/4.
5. Rollback: migrierte Kopie gelöscht; **Byte-Hash des Originals vor/nach Migration
   identisch** (`shaFile`-Vergleich, assertion „original untouched by migration/rollback").

Begrenzung: Die Demonstration deckt die Schema-Erweiterung auf Kopie und den
Datenbestandsvergleich ab; eine Feldmigration (v1-Records → v2-Spalten) ist wegen
fehlender Original-Schemadefinition (VC29) als SOURCE_GAP markiert.

## 2. Rollback mit Datenbestand (Batch-Ebene)

- ENOSPC (simuliert, als SIMULATED protokolliert): Fault-Seam wirft beim
  `batch:before_commit`-Punkt → `BatchOutcome.DefinitelyFailed("ENOSPC_SIMULATED…")`,
  Transaktion explizit gerollt zurück, **früher committete Batches bleiben exakt
  erhalten** (rows=2 vor/nach dem Fehlschlag).
- Commit-Fehler mit vollständigem Rollback: R8-D08 — zweiter Batch scheitert am
  Commit-Punkt → explizite unresolved-Dispositionsliste, früherer Batch bleibt, Retry des
  exakten unresolved-Sets committet, Endbestand 5/5 ohne Duplikate oder Lücken.
- Abbruch zwischen Writes (E07): Fault-Seam zwischen Records-Insert und Receipt →
  `DEFINITELY_FAILED`, Lesung über neue Verbindung: Records=0, Batches=0, Frontier=0
  („alles alt"); mit Mutant M3 (geteilte Transaktionen) bleibt der halbe Zustand dauerhaft
  → getötet durch E07.

## 3. Crash-Konsistenz an Commit-Grenzen (echte Prozessabbrüche, R9-E12 / R8-D19/D20)

Kind-JVM-Prozess an definierten Punkten mit SIGKILL beendet (Parent überwacht READY-Marker
auf stdout):

| Phase | Zeitpunkt des Abbruchs | Beobachtung nach Reopen (neue Verbindung) |
|---|---|---|
| A | nach Batches 2+1, **vor** terminalem Commit | rows=3, batches=2, frontier=3 dauerhaft; **kein** Terminal-Receipt/Fence |
| B | **nach** tatsächlichem Terminal-Commit, vor Antworthandling | Terminal-Row dauerhaft; Receipt-Bytes **identisch** zum vom Kind gemeldeten Wert; `reopenVerify` = REOPEN_VERIFIED |

Protokoll: SQLite DELETE-Journal + synchronous=FULL. Grenze: Host-SIGKILL ist kein
Stromausfalltest; WAL/EXTRA-Varianten nicht geprüft (P0.6).

## 4. Wiederanlauf aus Checkpoint (R9-E16 / R8-D01-Kandidatenteil)

- Workspace-Checkpoint: Quellkopie → simulierter Arbeitsplatzverlust → Wiederherstellung
  aus Checkpoint → Clean Build erfolgreich (`evidence/build/checkpoint_build.log`).
- Zwei Clean Builds desselben Quellstands → **identischer JAR-Hash** (deterministisch).
- Absichtlich defekte Build-Kopie → Compiler-Fehler, rc≠0, **kein Altartefakt** erzeugt
  (`evidence/build/broken_build.log`, `build_report.json: broken_build_failed=true`).
