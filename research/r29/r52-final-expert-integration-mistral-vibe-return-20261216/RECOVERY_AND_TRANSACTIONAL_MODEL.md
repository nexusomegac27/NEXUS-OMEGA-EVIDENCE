# RECOVERY_AND_TRANSACTIONAL_MODEL.md

**Objekt:** NEXUS_OMEGA_AXIOM_R52_FINAL_EXPERT_INTEGRATION_RETURN_MISTRAL_VIBE_R0
**Mandat:** EX-AUTOMATION — Recovery und transaktionale Verarbeitung
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

---

## 1. Transaktionale Grundstruktur für die finale Phase

Jeder Reparatur- oder Übergabeschritt in F0/F1-R1 folgt dem Muster:

```text
INTENT (Journal) → EFFEKT (anwenden) → DONE (Journal markieren)
```

**Recovery-Regel (labexekutiert):** Nach Absturz zwischen Effekt und DONE werden
nur nicht-markierte Schritte wiederholt; Effekte müssen idempotent sein, sodass
Doppelausführung unschädlich bleibt. Laborszenario: Absturz nach dem Effekt von
`fix_lint` vor der DONE-Markierung → Recovery wiederholt genau diesen Schritt,
kein Doppel-effekt.

## 2. Anwendung auf die R52_FINAL-Pfade

### 2.1 Digitaler Reparaturpfad (P0.1 → P0.3)

| Schritt | Transaktionsgarantie |
|---|---|
| P0.1 Source-Binding | Binding einmalig je K_task; Wiederholung → IDEMPOTENT_ACK |
| P0.2 Lint-Reparatur | Reparaturschritte journalführt; Abbruch → gezielte Wiederaufnahme |
| P0.3 Build-Provenienz | Provenance-Objekt entsteht erst nach abgeschlossenem, gebundenem Build; kein Teil-ACK |

### 2.2 Historischer T18-Pfad (P0.4)

Der T18-Pfad wird parallel **vorbereitet**, nicht ausgeführt, solange die
Rohdaten-Custody fehlt. Zustand: `HOLD_PENDING_CUSTODY` — kein synthetischer
Ersatz, keine aus Synthese abgeleitete Gerätevalidierung (Order Abschnitt VI
und C18/S18-Disziplin).

### 2.3 Übergabe des Dispatch Packs

Zustandsmaschine (unverändert aus R52-Cascade-Return, hier auf das Dispatch Pack angewendet):

```text
DISCOVERED → TRANSFER_REQUESTED → RECEIVED_UNVERIFIED → BYTE_VERIFIED
→ MANIFEST_VERIFIED → DURABLY_COMMITTED → RECEIVER_ACK
```

- Ohne Bytezugriff bleibt der Empfang `RECEIVED_UNVERIFIED` — der AXIOM-Deklaration
  (`a774acce…`, 26.524 B) wird hier ausdrücklich **kein** ACK erteilt
  (labexekutierte Entscheidung `NOT_VERIFIED`).
- Nach bestätigter Identität: Wiederverwendungsentscheidung nach Evidence-Delta
  (0 B Nutzübertragung der 45,1-MB-Returns bei bestätigter Cursor-Custody;
  Custody bleibt bis zur AXIOM-Prüfung Attest).

## 3. Crash-Konsistenz zwischen Persistierung und ACK

Receipts sind **eine Funktion der persistierten Bytes** — sie werden nicht
„gesendet", sondern beim Empfänger aus dem Bestand ableitbar. Ausfall-Szenarien:

| Ausfall | Verhalten |
|---|---|
| Vor Persistierung | Kein ACK, Zustellung wiederholt (idempotent) |
| Nach Persistierung, vor ACK | Receipt beim Boot aus Bytes rekonstruiert |
| Doppelzustellung | IDEMPOTENT_ACK, keine Doppelbelegung |
| Gefälschtes ACK | Verifier gegen Persistenzmenge → REJECT |

## 4. Konflikt- und Blocker-Verhalten in der Endphase

- **Work Conserving:** Teilblocker (T18-Custody) stoppen nur sich selbst; P0.1–P0.3
  und die P0.5-Vorbereitung laufen weiter (labexekutierte Wellenlogik).
- **Konkurrierende Branches** (T18-Pfad vs. digitaler Reparaturpfad): beide
  Historien bleiben erhalten; Zusammenführung ausschließlich in P0.5 durch die
  unabhängige F2-Adjudikation — niemals durch automatischen Merge.
- **Keine Governance-Automatik:** Jede Freigabe (Operator), jede Adjudikation (AXIOM)
  bleibt außerhalb der automatisierten Zustell-/Recovery-Mechanik.

## 5. Status

Alle Aussagen: DESIGN + LAB_SYNTHETIC_EXECUTED. Es wurde keine CASCADE-Runtime
aktiviert, kein NEXUS-Produkt berührt, kein Gerätezugriff ausgeführt.
