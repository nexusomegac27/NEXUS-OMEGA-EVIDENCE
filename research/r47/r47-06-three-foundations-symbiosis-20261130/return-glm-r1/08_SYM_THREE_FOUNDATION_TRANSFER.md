# R47-06 GLM-R1 · 08_SYM_THREE_FOUNDATION_TRANSFER (R47-06-SYM) — 2026-12-01

Status: ACTUAL (synthetisch, End-to-End über mock FUSION-Verifikation + EGASO-Konsolidierung + mock BORDER). Cross-lane Identifier R47-06-SYM-O-0001/r00, kein neues Round-Objekt. Alle Kandidaten-IDs bleiben Kandidaten; KEIN Registry-Mutation, KEINE Adoption.

## Versuchsaufbau

NS005-Kandidatin (T0005-Korrektur, Formel 0.25*(v+4·u_b²)) durchläuft drei unabhängige Gates:
1. FUSION: numerische Verifikation an der shared-bias Fixtur (fusionVerify, Seed 47051-Familie, Akzeptanzfenster Coverage [0.93,0.97], strikte Ordnung ggü. naive).
2. EGASO: Konsolidierung K0 (Original-Evidenz) → K2 (ausführbare Kapsel); Kapsel pinnt Quelle/Parent, Modell/Annahmen, Einheiten/Frame/Zeit, Skill-Code+Version+SHA, Harness, Evaluator+Holdout-Identität, exakte Test-Inputs/expected/observed, Ausschlüsse, Kosten, Authority-Scope/Expiry, Rollback-Quelle, unabhängiges Readback.
3. BORDER: submit mit vollständiger Manifest-Pflicht, Digest = SHA-256 der eingereichten Bytes, unabhängige Readback-Bestätigung.

## Ergebnisse (Seeds 478301..478304)

- **SYM06-01 (valide Kandidatin)**: Coverage .9495 (F=1.25) im Fenster → fv.ok; Konsolidierung K0→K2 (k3=false, k4=false); BORDER submit RECEIVED, Readback-Match. Endzustand: **CANDIDATE_RECEIPT_VERIFIED**; Adoptionsversuch → ADOPTION_NOT_AUTHORIZED; K4-Kanon-Adoption NOT_AUTHORIZED (separate Autorisierung erforderlich).
- **SYM06-02 (valide Identität, falsche Wissenschaft)**: Original-Formel 0.25*(v+2·u_b²) (F=0.75) mit validelem Digest + Signatur: Coverage .858 außerhalb des Fensters → **REJECT, terminal**; Adoptionsversuch → ADOPTION_BLOCKED_REJECTED. Befund: valide Identität + valide Signatur conferieren KEINE wissenschaftliche Validität.
- **SYM06-03 (korrekte Formel, falsche Route)**: Dieselbe korrekte Formel (numerisch fein, Coverage .9495) scheitert unabhängig an (a) SCOPE_MISMATCH (Overreach-Claim „gültig für dynamisches KF-Fusion mit beliebigen dt") und (b) AUTHORITY_REVOKED (revoked/stale Grant zwischen Validierung und Effekt). Formelqualität ersetzt weder Scope- noch Authority-Prüfung.
- **SYM06-04 (paired End-to-End, Kosten)**: Baseline-Neuforschung 4000 Reps, Coverage .9495 vs. EGRR-E0-Wiederverwendung 400 Reps, Coverage .955 mit PROVEN Preconditions — Kostenfaktor 10 zugunsten der Wiederverwendung bei äquivalenter Verifikationslage; Retention nach Rollback erhalten (rev3, restoredFrom 1, payloadHash b7f49cbe…b95e9); Promotion NICHT durchgeführt; Adoptionsversuch → ADOPTION_NOT_AUTHORIZED.

## Konjunktives Symbiose-Gate (Symbiose-Vertrag)

Proposed Integration erfordert ALLE drei unabhängigen Evidenzklassen: FUS-Wissenschaftlichkeit ≠ SO-Generalisierbarkeit ≠ AB-Authentizität; keine numerische Mittelung von Validität und Authority; fehlende Pflichtbedingung → getyptes PARTIAL/SOURCE_GAP/QUARANTINE oder REJECT; keine unverifizierte Adoption. In dieser Lane: höchster erreichbarer Zustand = CANDIDATE_RECEIPT_VERIFIED (K2) mit separater Readback-Bestätigung; K3 (unabhängiger Transfer) nur als Testdesign, K4 nie erreicht — korrekt, da K4 eine operatorseitige Autorisierung voraussetzt, die nicht existiert.

## Grenzen

- Alles mock/synthetisch; kein Live-Border, keine echte Kryptographie über lokale Fixture-Signaturen hinaus; „Agent skill exact same numerical result without learned discovery is algorithm correctness only" — der Pilot (PL) zeigt deterministische Fixture-Arme, KEINE LLM-Wirksamkeit (NOT_LLM_EFFICACY); Custodian NOT_ESTABLISHED.
