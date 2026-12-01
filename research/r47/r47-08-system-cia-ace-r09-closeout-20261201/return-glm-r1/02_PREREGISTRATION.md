# 02_PREREGISTRATION — R47-08 (GLM-R1-Lane) — 2026-12-01

**Gefroren vor dem Accepted Run** (siehe 03_FIRST_SEALED_FINDINGS.md für die ehrliche Reihenfolge: Pilotläufe zur Kalibrierung der frozen expectations fanden VOR diesem Seal statt und sind im D-Ledger ausgewiesen).

## 1. Prüfumfang

Alle 40 Prüfdesigns des versiegelten Orders (§G) mit tatsächlichen ausführbaren Programmen, eingefrorenen Erwartungen, unabhängigen Referenzorakeln, Positivkontrollen und gezielten Einzelfehlermutationen:

SYS08-01..12, FUS08-01..06, CIA08-01..06, ACE08-01..06, SO08-01..04, SYM08-01..04, BT08-01..02 = **40**.

## 2. Eingefrorene Erwartungen und Toleranzen

| Witness | Frozen expectation (Toleranz) |
| --- | --- |
| SYS08-01 | E2E-Pipeline in-process: Effekt COMMITTED + unabhängiger Readback `adopted:true` |
| SYS08-02 | Alle 6 Parser-Negatives getypt DENY (DUPLICATE_KEY, ESCAPED_UNICODE_KEY, NaN-Token, UNSAFE_INT, UNKNOWN_SCHEMA, 1e999); Positivkontrolle akzeptiert |
| SYS08-03 | Manifest-Bytegröße/-SHA aus tatsächlichen Bytes; empty/partial/wrong-SHA/wrong-size je getypt DENY |
| SYS08-04 | C2 → DENY; all-NOT_RUN → DENY; legitime unvollständige Evidenz → QUARANTINE (nicht Reject) |
| SYS08-05 | ID+Payload-Dedupe ohne neuen Effekt; distinct-ID-same-value gültig; ID+changed payload getypt Konflikt, Receipt erhalten |
| SYS08-06 | Stale-Fence abgelehnt, newer Fence committed, Budget durchgesetzt |
| SYS08-07 | Crash before commit: kein Effekt; crash after journal: Effekt durable; Lost ACK → UNKNOWN via Readback, kein Auto-Retry |
| SYS08-08 | Journal-Replay nach Crash: Zustand identisch |
| SYS08-09 | 3× Rollback byte-exakt; stale CAS abgelehnt |
| SYS08-10 | 6 Autorisierungsfälle: nur vollständiger Grant zur Effektzeit erlaubt |
| SYS08-11 | PENDING/REJECT → Effekt NONE; nur APPROVE_SCIENCE + separates AUTHZ → COMMITTED |
| SYS08-12 | Projektion ohne Sensitive, inert, token-neutral offline |
| FUS08-01 | max Dev SR-UKF vs analyt. KF ≤ 1e-9 (Seeds 480201.., unabhängig von R47-7) |
| FUS08-02 | Φ-Semigroup ≤ 1e-12; Qd-Semigroup ≤ 1e-10; variable dt ≤ 1e-9 |
| FUS08-03 | scalar fake-Joseph ≤ 1e-15 bei optimal Gain; Suboptimalkluft > 1e-4; vector ≤ 1e-14 |
| FUS08-04 | Negative-Wm0-Exaktheit ≤ 1e-12; NaN/NON_PD/NON-SYMMETRIC getypt |
| FUS08-05 | Momente x²/x³ exakt ≤ 1e-12; cross 0,8 genuine vs 0,48 Zeilenmutant; 5000-Schritte-Stress ≤ 1e-9; Kovarianzkontrolle beschränkt |
| FUS08-06 | Drift-Bound 0,15 überschritten (getypt); naive Fusion gegenüber ρ=0,8-Truth überkonfident (0,5 < 0,9); CI konservativ; synthet. NEES≈2±0,35, NIS≈1±0,2; |ρ₁(Innov)| < 0,1 |
| CIA08-01..06 | Siehe Abschnitt 4; keine Überlegenheitsbehauptung eines Arms |
| ACE08-01..06 | Siehe Abschnitt 5 |
| SO08-01..04 | Siehe Abschnitt 6 |
| SYM08-01..04 | G_FUS AND G_SO AND G_AB AND G_AUTH; Teildurchlässe niemals adoptierend |
| BT08-01..02 | DESIGN ONLY; phone pose ≠ human pose; Checkpoint PLANNED_NOT_BOUND |

## 3. Seeds (eingefroren)

- FUS08: 480201..480209 (disjunkt zu R47-7-Seeds 479101..479111)
- CIA08: 480301..480399 (Init-Stream 480301, Arm-Streams je Witness fixiert)
- ACE08/SO08: 480401..480405; Holdout-Reserve 480501..480599 (in diesem Run NICHT verwendet; keine LLM-Trainingsexposition → Holdout NOT_APPLICABLE_SYNTHETIC)

## 4. CIA08-Verträge (gemäß 04_CIA_ACE_PROTOCOL.md)

- Arme CIA-C0..C4 mit identischen Tasks (200), identischen Agenten (9), identischen Budgets; Zufallsreihenfolge/Mehrheitskorrektheit im synthetischen Modell kontrolliert.
- Beneficial Revision und Harmful Conformity werden gegen exakte Ausgangs-Denominatoren gezählt; No-Exchange-Instabilitätsbaseline (gleiche Initialantworten, frischer Flip-Stream p=0,05) als Vergleichsmaßstab.
- Equicorrelation-Formel ausschließlich als illustrative numerische Null, nicht als Quorum-Maß.
- **Keine echten LLM-Agenten im Lauf** (nicht autorisiert): alle Aussagen gelten für das deterministische synthetische Modell, nicht für LLM-Verhalten.

## 5. ACE08-Verträge

- Frozen Korpus (3 synthetische Quellen mit Hash-Pinning); Fallen: korrekte Zahl aus falschem Experiment, Scope-Transfer, Fabrizierte Zitation, Nicht verfügbare Quelle → SOURCE_GAP; executable Derivation gegen unabhängigen Oracle; Capsule-Hash-Kette append-only.

## 6. SO08-Verträge

- makeTasks08: LCG(seed), je Wert genau ein u()-Aufruf, Reihenfolge a,b; a=2+floor(u()*20), b=2+floor(u()*20); T2-Antwort (a·b+7)%101; T3-Fixtur (a·b·2+7)%101. Penalty-Scoring (+1/−1/0). Ehrliche Grenze: Der NONE-Arm nutzt dieselbe Mechanik wie APPLICABLE (Fixtur-Limitation, dokumentiert); Differenzierung nur über IRRELEVANT/WRONG_DOMAIN/ABSTAIN.

## 7. Ausführungsklassen

- SYS08-01: SYNTHETIC_IN_PROCESS; echte HTTP-Transporte und echte SQLite-DB: **NOT_RUN** (Sandbox ohne Sockets/SQLite).
- Alle physischen Zeilen: DESIGN_OR_SYNTHETIC_ONLY.

## 8. Akzeptanzregel

Acceptance = ALL_PREREG_CHECKS_PASS genau dann, wenn alle 40 Witnesses PASS. Ein erwarteter Negativbefund gilt als PASS nur mit getyptem Negativnachweis; erwartungswidrige Befunde werden als FAIL mit Details berichtet.

## 9. Amendments (append-only)

- **D-01 (Pre-Accepted-Run):** JSON.parse-Reviver beobachtet DUPLICATE KEYS nicht (Parser behält still den letzten). Fix: Raw-Key-Tokenizer (rawKeyScan) mit per-object Duplikaterkennung + \uXXXX-Alias-Erkennung. Pilot: SYS08-02 FAIL → nach Fix PASS.
- **D-02:** chol() bricht bei NaN NICHT (NaN<=0 false) und wirft CHOLESKY_FAILURE statt NON_PD_FAILURE. Fix: cholChecked (Symmetrie + Endlichkeit + PD, getypte Umcodierung). Pilot: FUS08-04 nan_typed false → nach Fix true.
- **D-03:** Van-Loan-Return heißt Phi (nicht Fd); Semigroup-/variabel-dt-Witnesses korrigiert.
- **D-04:** CIA08-04-Baseline maß Sampling-Rauschen statt Instabilität (verschiedene Seeds). Fix: gleiche Initialantworten, frischer Flip-Stream p=0,05.
- **D-05:** SO08-04-Queue-Bound 20 erzeugte keinen Overload (genau 20 RESEARCH-Receipts). Fix: Bound 10 → 10 enqueued, 10 überlastet.
- **Speicher-Anpassung (nicht wissenschaftlich):** Stresslauf 20000 → 5000 Schritte wegen 16-MiB-Sandbox-Limits; frozen expectation unverändert ≤ 1e-9.

Pilotläufe: 35/40 → Fixes D-01..D-05 → 39/40 → D-02-Rest → **40/40 (Accepted Run)**.
