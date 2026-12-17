# Sequential Spec & State Model — R52_2_8 · Revision r0

## 1. Session-Zustandsautomat (genau ein SessionOwner pro Scope)

```
                    ┌──────────────────────────────────────────────┐
                    │                                              │
                    ▼                                              │
   ┌──────┐  requestFlush+bindStop   ┌────────────────────┐  seal() alle     ┌──────────────────┐
   │ OPEN │ ───────────────────────► │ STOP_BOUND_DRAINING│ ──Vorbedingungen─►│ TERMINAL_SUCCESS │
   └──────┘                          └────────────────────┘  gemeinsam erfüllt └──────────────────┘
      │  markTerminalIncomplete            │    ▲                │                        │ idempotent:
      ├──────────────────────────────────► │    │                │ TOCTOU-/Barrieren-     │ seal()/reopen()
      │  (separater Abbruchvertrag,        │    │ offer():       │ Verletzung → REFUSED   ▼
      │   atomar, kein refused seal)       │    │ Cutoff-        │ (kein Fence,           (Receipt-Bytes
      ▼                                    │    │ equality/      │  kein Receipt)          unveränderlich)
┌─────────────────────┐                    │    │ window geprüft │
│ TERMINAL_INCOMPLETE │                    │    └────────────────┘
└─────────────────────┘                    ▼
                              offer(): at ≥ drainCutoff → RejectedCutoff
                                       T0 ≥ winEnd      → RejectedOutOfWindow
```

- **Refused seal ist kein terminaler Übergang**: schreibt weder Fence noch Receipt (D14, M2-gekillt).
- `TERMINAL_SUCCESS` ist idempotent: erneutes `seal()`/`reopen()` liefert **identische Receipt-Bytes** (D16/D17, C07, D20).
- `TERMINAL_INCOMPLETE` entsteht nur über den separat definierten, atomaren Abbruchvertrag, nie durch einen verweigerten Seal.

## 2. Commit-Zustandsklassifikation (P0.6, nie aus Fehlercode allein)

| Ereignis | Klassifikation | Transaktionszustand | Nachweis |
|---|---|---|---|
| COMMIT zurück, Bestätigung | `COMMITTED_CONFIRMED` | inaktiv | D06–D08, D16 |
| COMMIT → SQLITE_BUSY | `ACTIVE_RETRYABLE` | **aktiv (verifiziert per In-Connection-Probe)** | D10, C16 |
| BEGIN IMMEDIATE → BUSY | Beginn fehlgeschlagen | **inaktiv (verifiziert)** — nie als „aktive Transaktion" beansprucht | D09, M12-gekillt |
| Fehler mit aktivem TX (z. B. PK/ENOSPC) | `DEFINITELY_FAILED` | Rollback, dann inaktiv | D08, C15, D31 |
| Fehler nach COMMIT-Rückkehr (ACK lost) | `UNKNOWN_OUTCOME` | unbekannt → Reconcile aus tatsächlichen BLOB-Bytes auf neuer Verbindung | D11, C17, C24 |
| Timeout | kein Rollback-Beweis; Statement-ABORT ≠ Transaktions-Rollback | verifiziert | Harness-Design |

## 3. Offer-Dispositionsvertrag (per event, Ankunftsfolge)

```
offer(bytes, arrival):
  TERMINAL?            → throw SESSION_TERMINAL
  Syntax invalid       → RejectedInvalid (Audit separat, nie in U)
  I ∈ U, bytes gleich  → RetryDuplicate (Zähler separat)
  I ∈ U, bytes anders  → StickyConflict (sticky über STOP/Terminal)
  STOP_BOUND:
    at ≥ cutoff        → RejectedCutoff (Gleichheit ausgeschlossen)
    T0 ≥ winEnd        → RejectedOutOfWindow
  Reorder:
    unter releasedem Frontier ODER > W hinter reserviertem Frontier → RejectedLate
    Schlüssel bereits reserviert → RetryDuplicate
    Kapazität erschöpft → RejectedOverflow (sticky) + R
  sonst                → AdmittedReserved (+ inklusive Releases T0 ≤ H−W in kanonischer K-Ordnung)
```

U = C ⊎ R ⊎ P ⊎ X (mengenbasiert, konkrete immutable IDs + Digests); Reservierung ist kein Commit; keine Rückwärtsfreigabe bei unklarem Store.

## 4. Seal-Vorbedingungen (gemeinsam geprüft, sonst REFUSED ohne Schreibzugriff)

1. Zustand STOP_BOUND_DRAINING und `firstValidStop` gesetzt
2. mindestens ein committed Event (keine vacuous truth)
3. exaktes Pflichtsensor-ACK-Set {acc, gyro} **nach** zugehöriger Flush-Anforderung (Generation/Request-ID; stale/duplicate/pre-request/unexpected genügen nicht)
4. bewiesene Queue-/Offload-Barriere (Executor idle)
5. kein pending/unresolved, kein materieller sticky conflict, kein sticky overflow
6. alle committed Events im Fenster `[start, min(deadline, firstValidStop))`
7. frische unabhängige Readback-Inventarübereinstimmung
8. **TOCTOU-Wächter**: vorab gelesene Snapshot-Version wird innerhalb der finalen BEGIN-IMMEDIATE-Transaktion erneut verifiziert; Inkonsistenz → Rollback + REFUSED ohne Fence (D18)
9. nach Commit: erneute unabhängige Lesung der **tatsächlichen** Receipt-Bytes vor gemeldetem Erfolg; Abweichung → `NOT_VERIFIED`

## 5. Linearisierbarkeit

Konkurrierende Historien (offer vs. STOP, drain vs. seal, reconcile vs. retry) werden über deterministische Latches/Joins gesteuert (D25: 25 Interleavings, C11) und gegen die obige Sequential-Spec geprüft; beobachtete Dispositionen sind in den Ledger-Einträgen protokolliert. Kein universeller Korrektheitsbeweis aus der endlichen Testmenge.
