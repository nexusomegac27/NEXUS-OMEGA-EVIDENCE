# 08 · INTEGRATIONS- UND ROLLBACK-PLAN — Version A · MISTRAL/VIBE · R52_2_6

Status: PLAN (C1_DESCRIPTIVE_ONLY). Ausführung erst nach AXIOM-Adjudikation und separater
Operator-Freigabe (CURSOR = HOLD_OUTSIDE_ROUND).

## 1. ModularisierungsReihenfolge (AbhängigkeitsOrdnung)

1. **M1 KernIdentität (B)** — Identity-Ledger, Byte-Bindung, DispositionsSemantik. Keine
   Abhängigkeiten; alles andere baut darauf auf.
2. **M2 ZeitAutorität (A)** — Stop-Ticket, Cutoff-Vertrag, Watchdog, Seal-Prädikat.
   Hängt nur von M1-DispositionsTypen ab.
3. **M3 Reorder/Watermark (C)** — Highwater, FensterFreigabe, PartitionDeterminismus.
   Benötigt M1 (Admission) + M2 (Cutoff-Ordnung).
4. **M4 Persistenz (D)** — durable Store, Receipts, Terminal-Fencing. Benötigt M1.
5. **M5 Export/Recovery (D)** — HerkunftsMarken, Readback. Benötigt M4.
6. **M6 KalibrierAdapter (E)** — vollständig isoliert; keine Abhängigkeiten zu M1–M5.
7. **M7 Build/Register (F)** — unabhängig; Register-Spalte Varianten.

Begründung: M1 zuerst, weil IdentitätsSemantik der einzige gemeinsame Datentyp aller
Dispositionsverträge ist; M2 vor M3, weil FreigabeOrdnung von der Cutoff-Ordnung abhängt;
E und F bewusst entkoppelt, um KandidatenIsolierung (keine Patch-Inseln im kritischen Pfad)
zu wahren.

## 2. Migration

- **Datenbestand:** historische Tabellen bleiben byteidentisch; neue Vertragsfelder nur
  additiv (z. B. DispositionSpalten, TerminalGuard-Trigger). Kein Umschreiben historischer
  Bytes (Auftragsregel).
- **Registrieren:** 36-Artefakte-Vorschlag bleibt Vorschlag; Bindung erst nach AXIOM-Adjudikation;
  append-only.
- **Konfiguration:** W, Deadlines, Queue-Grenzen als explizite, versionierte Parameter; keine
  neuen Schwellen als „historisch“ deklariert.

## 3. Rollback (Ursprungserhalt)

- Jede Stufe M1–M7 wird hinter einem funktionalen Schalter geführt; Rollback = Schalter auf
  Ursprungspfad, ohne DatenMigration rückabwickeln zu müssen (additive Felder bleiben
  ungenutzt und lesbar).
- Vor jeder Stufe: VollSicherung (ByteSnapshot) + verifizierter Readback-Hash.
- Rollback-Test: nach jedem Rollback muss T-D6 (Receipt-Vollständigkeit) und T-A8
  (Generation-Fencing) unverändert bestehen.

## 4. SicherheitsInvariante (nicht verhandelbar)

`offered = committed ⊔ rejected ⊔ pending ⊔ unresolved` — exakt disjunkt, unveränderliche
Payload-Bindung, Retry-/Conflict-/Kontrollversuche separat auditiert. Durable Erfolg
impliziert: STOP gebunden, Drain bewiesen, Persistenz bestätigt, kohärenter Terminalzustand
verifiziert, pending = unresolved = 0. Test-only-Erfolg ist als solcher zu markieren und
impliziert niemals durablen Erfolg.

## 5. Residuale Blocker

- F0-Kriterien fehlen (MF-4): M7 kann nicht abschließen; IR4 blockiert.
- Private Evidenz (T18, R5-Bytes, 30 adversarielle Szenarien): IR1/IR2 bleiben für diesen
  Agenten offen bis Autorisierung oder AXIOM-internes Replay (AD-2).
- Physische Gates (PIXEL, OPPO) und F2: später, getrennt; keine Digital-Ersatzprüfung.
