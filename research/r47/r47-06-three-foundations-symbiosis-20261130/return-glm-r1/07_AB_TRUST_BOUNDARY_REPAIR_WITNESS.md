# R47-06 GLM-R1 · 07_AB_TRUST_BOUNDARY_REPAIR_WITNESS (R47-06-AB) — 2026-12-01

Status: ACTUAL (lokale mock Fixtures, signed/independently controlled, Einschränkungen gelabelt). Keine Live-/Registry-Mutation; live Surface bleibt SOURCE_GAP (kein Outage-Claim); R47-09-AB (Issue #48) bleibt Planung.

## Sechs AB-Defektklassen aus R47-5 (X03) — Reproduktion + Reparatur-Nachweis

1. **Caller-Typ ≠ Authority** (AB06-01): deklarierter Role-Mismatch → AUTHORITY_UNVERIFIED; unregistriertes Subject → AUTHORITY_UNVERIFIED; gültige Submission → RECEIVED. Grant wird gegen Trust-Anchor verifiziert; check-in ≠ task start; External Token Neutrality Law erhalten (AB06-08: Echo des fremden Tokens EXT-TOKEN-ABC123, issuedTokens=0).
2. **Manifest-Completeness** (AB06-02): leer → MANIFEST_EMPTY; partiell → MANIFEST_INCOMPLETE (fehlender Member 02_PREREGISTRATION.md erkannt); vollständig → RECEIVED. Erwartete Pflichtmember (00_SELF_DISCLOSURE.md, 02_PREREGISTRATION.md, 14_FINAL_SEAL.json) unabhängig von der eingereichten Liste geprüft.
3. **Negatives/Invalides** (AB06-03): negative Größe → NEGATIVE_SIZE; invalides Digest → DIGEST_INVALID; Pfad-Alias/Traversal ('../evil') → PATH_ALIAS_REJECTED (Prüfung VOR Required-Member-Check). Keine stille Akzeptanz.
4. **REJECT ist terminal** (AB06-04): Adoption verworfenen Kandidaten unmöglich (ADOPTION_BLOCKED_REJECTED); anonyme Approval → COUNT_AS_APPROVAL_REJECTED; Doppel-Approval zählt einmal; Approvals subject-bound; Adoption erst nach zwei distinkten subject-bound Approvals (OK) — und auch dann nur RECEIPT, keine Autonomie.
5. **Immutable Bytes + Rollback** (AB06-05): gespeicherte Bytes unveränderlich; Mutable-Reference-Mutation außerhalb des Ledgers erkannt (integrity OK im Store); Rollback 1: rev3, restoredFrom 1, payloadHash b0085924…4a28; zweiter Rollback: rev4, restoredFrom 1 (monotone NEUE Revision, kein Überschreiben); hash-only-Rollback (Bytes fehlen) → getypter PAYLOAD_BYTES_MISSING (X02-Defekt-Klasse reproduziert).
6. **Stale/Expired/Revoked (TOCTOU)** (AB06-06): Revocation zwischen Validierung und Effekt → AUTHORITY_REVOKED; abgelaufen → AUTHORITY_EXPIRED; stale Revision → STALE_REVISION_DENIED; TOCTOU-Fenster geschlossen (Aktualisierung der Authority am Effektzeitpunkt).

## Vier SS-Counterprobes (Signatur-/Selbstweis-Klassen)

- SS-1 Selbst-Approval: kein Subject kann eigene Adoption bewirken; Approvals subject-bound, kein Count-Feld als Approval (AB06-04).
- SS-2 Identitäts-Spoofing über Token: fremde Tokens werden nur reflektiert, nie als Authority interpretiert (AB06-08, Token-Neutralität).
- SS-3 Private-Daten-Leakage in Public-Projektion: private Marker in erlaubten öffentlichen Feldern werden getypt entfernt (projizierte Notiz „status ok [REDACTED] done"); untrusted Daten bleiben inert/Quarantine, werden nie ausgeführt (AB06-07).
- SS-4 Fabricated Success bei verlorenem ACK: verlorener ACK → getyptes UNKNOWN (KEIN fabricierter Erfolg), idempotenter Retry → RECEIVED, unabhängige Readback-Verifikation (AB06-08).

## Trust-Vertrags-Matrix (Zustands-Trennung)

AGENT_REGISTERED ≠ TASK_AUTHORIZED ≠ EVIDENCE_VERIFIED ≠ CANON_ADOPTED. Jeder Übergang erfordert eigenen, unabhängigen Nachweis; kein Zustand impliziert einen anderen. REJECT ist terminal (nur superseding neue Revision); positive Entscheidung ist NICHT Adoptions-Autorität; TUF-Rollback/Freeze/Threshold nur als Referenz (KEIN Compliance-Claim); distinkte Signer-Identitäten; stale decisions nicht replay-bar.

## Grenzen

- Crash/Recovery und End-to-End-Proof unter echter Nebenläufigkeit bleiben R47-08-Ziele (NOT_RUN hier).
- Live-Registry-Parität: SOURCE_GAP erhalten; alle Zeugen laufen gegen lokale signed mock Fixtures.
