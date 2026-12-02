# 12_IAP_PERMISSION_AND_EFFECT_CONTRACT - NEXUS-IAP V0.2 (Kandidat)

Status: Kandidat, LOCAL_DRY_RUN_MOCK_ONLY, rein synthetische Konstanten. Kein Production-Write, keine echten Credentials, kein Live-Push, keine Webhook-Aktivierung.

## Reparierte Defektklassen (gegenueber den Lane-Befunden der Adjudikation)

| Klasse | Befund (Adjudikation) | Reparatur in V0.2 | Design |
| --- | --- | --- | --- |
| X01 Principal-Binding | Capability-Handle nicht am Effektpunkt gebunden; ok=true trotz fehlender Berechtigung | Binding-Pruefung (principal, action, digest, revision, policy) VOR dem Effekt; DENIED_INSUFFICIENT_PERMS/DENIED_*_MISMATCH | P01, P02 |
| X02 Stale Digest | separater Readback UNKNOWN_EFFECT/Hash false, trotzdem IDEMPOTENT gelesen | readbackStored vergleicht gespeicherte Bytes/Digest; IDEMPOTENT_STALE_DIGEST_MISMATCH statt stiller Idempotenz | P04 |
| X03 Duplicate Created | zwei CREATED_LOCAL Receipts, gleicher Head | deterministischer Effektschluessel action+path+digest; REPLAY_IDEMPOTENT_NO_NEW_EFFECT | P04, P08 |
| X04 Aggregat-Limit | nur Per-Member-Limit, Gesamtumfang 2x900000 B akzeptiert | payloadBytes > 1e6 -> REJECTED_AGGREGATE_LIMIT vor Effekt | P06 |
| X05 Untrusted Workflow | statischer Linter PASS auf untrusted workflow_run/checkout | REFUSED trotz Linter-PASS; Ausfuehrung niemals erlaubt | P11 |

## Permission-Matrix (V0.2, Mock)

- Principals: synthetisch (metadata:read bzw. metadata:read + effect:write); Unbekannte -> UNKNOWN_PRINCIPAL.
- Token: audience-gebunden, exp-gebunden, an (action, digest, revision, policy) gebunden; jede Nichtuebereinstimmung -> DENIED_*_MISMATCH.
- Reihenfolge im submit: Revocation -> Perms -> Auth -> Expiry -> Binding -> Aggregate-Limit -> Pfadsicherheit -> CAS -> Effekt -> Readback -> Receipt.
- CAS: erwarteter Head mussmatchen; Mismatch -> CAS_MISMATCH_NO_FORCE_PUSH; kein Force-Push-Pfad.
- Widerruf zwischen Validierung und Effekt -> DENIED_REVOKED, kein neuer Effekt (P03).
- Webhook: HMAC ueber raw bytes, Allowlist, Dedup, Expiry, kein Auto-Start (P12).
- Offline-Fallback: SUBMITTED_PRIVATE_FALLBACK; Widerruf sperrt; kein Auto-Start (P13/P14-Cluster).

## Transport != Wissenschaft

Transport-Verdict (BUILD_PROVENANCE_ONLY) ist ein separates Feld und impliziert niemals ein wissenschaftliches Verdict; Attestation-Scope beschraenkt sich auf Build-Provenance (P14). Label der gesamten Rueckgabe: NOT_LLM_EFFICACY.

## Grenzen

Alle Interaktionen laufen gegen den Mock-Broker iapMakeBrokerV02 im Runner. Es wurde kein echtes GitHub-System im Bewertungspfad kontaktiert; die Zustellung dieser Rueckgabe selbst erfolgt ausserhalb des Bewertungspfads.
