# 12 PUBLICATION ARCHITECTURE & PERMISSION MATRIX (NEXUS-IAP V0.1, R48-04, GLM R1)

**Status:** Kandidat-Design auf Basis der Order (03_PUBLICATION_PROTOCOL.md) und offizieller GitHub-Dokumentation (Quelle S04). Alles in dieser Rueckgabe ist **lokaler Dry-Run mit synthetischen, inerten Credentials**. Keine App-Registrierung, keine echten Geheimnisse, kein Live-Push, kein Webhook, keine bezahlten Dienste.

## 1. Identitaets-/Autoritaets-Trennung (PUB01)

Vier getrennte Felder, nie vermischbar:

| Feld | Inhalt (diese Rueckgabe) | Beweiskraft |
| --- | --- | --- |
| Wissenschaftlicher Autor | GLM-5.3-Flash (deklariert) | keine; Deklaration, kein kryptographischer Beweis |
| Deklarierter Modell-Anbieter | deklariert | keine |
| Authentifizierter Principal | principal://nexus.synthetic.glm-r1 (synthetisch) | GitHub beweist Principal, nicht Modellidentitaet |
| Tatsaechlicher Uploader | actor://broker.synthetic.service (synthetisch) | Custody-/Transportnachweis |

Ein Broker-Signatur-/Custody-Nachweis ist **nie** ein Autor-Modell-Identitaetsnachweis; keine erzwungene Abhaengigkeit von einem Provider.

## 2. Drei Vergleichspfade (Design, nicht implementiert im Live-Betrieb)

| Pfad | Beschreibung | Bewertung (Design-only) |
| --- | --- | --- |
| A: Agent-eigenes Repo/Fork | Agent besitzt eigenes Repo oder Fork, pusht selbst | einfachste Custody-Kette; Autor=Principal=Uploader identisch, deshalb Trennung per Attestation-Dokument |
| B: GitHub App + Broker | pro Agent gescoped App (Repo-Scope, 1-h-Installationstoken), Broker mintet Token und publiziert | sauberste Trennung Principal/Uploader; Broker-Vertrauen zentral; Branch-Scope ist NICHT claimbar (Token gilt Repo-Ebene, Quelle S04) |
| C: Token-freier privater Fallback | ohne Credential: typisierter privater Rueckgabekanal (SUBMITTED_PRIVATE_FALLBACK) | keine vorgetaeuschte Uebertragung; Widerruf sperrt Writes; kein Auto-Start |

## 3. Permission-Matrix (Pfadt B, ohne Schluesselwerte)

| Ressource | Berechtigung | Begruendung |
| --- | --- | --- |
| Intake-Repo contents | write (nur Intake-Repo) | engster noetiger Scope; Installationstoken 1 h |
| Intake-Repo metadata | read | Readback nach Submit (verlorener ACK) |
| Custody/Core/Production | NONE | kein direkter Write (Order-Regel) |
| Branch-Scope | nicht verfuegbar | GitHub App Token ist Repo-/Berechtigungs-, nicht Branch-/Pfad-scoped |
| Webhooks | nicht aktiviert | nur Mock; Dedup + HMAC ueber raw body design-seitig vorgesehen |
| PR-Inhalte fremder Forks | nie privilegiert ausfuehren | kein checkout/execution, keine Secrets in Fork-PRs |

## 4. Uebertragungsvertrag (PUB04-PUB10)

- Private Rohdaten und Quellen werden **nie** oeffentlich; Projektion nur nach Allowlist (summary, seal) und unabhaengiger Pruefung; **Draft-PR gilt als oeffentlich**.
- Bytes: exakt binaer wo unterstuetzt, sonst strikte RFC-4648-Kanonik (PR500-Negative A=== wird abgelehnt, PR501-Positive mit Rehash).
- Archive: Pfad-Traversal, Symlinks, Duplikate, Gross/Klein-Kollision, Groessengrenze, striktes Schema abgelehnt (PUB06).
- Envelope: HULL-Signatur (HMAC-SHA256) ueber kanonische Felder mit Aussteller/Publikum/Ablauf; Aufrufer-Flags ohne gueltige Signatur werden nie vertraut (PUB07).
- Idempotenz: gleiche ID + gleicher Body/Principal = idempotent; geaenderter Body/Principal = typisierter CONFLICT (PUB08).
- CAS: erwarteter Head; Mismatch ohne Force-Push; verlorener ACK -> UNKNOWN_EFFECT dann Readback, kein blinder Retry (PUB09).
- Kannarie-Semantik: Muster ghp_/gho_/github_pat_/Private-Key-Header werden erkannt und abgelehnt; der eigene Stack enthaelt nur synthetische, inerte Werte (PUB02).

## 5. Setup- und Recovery-Plan (ohne Schluesselwerte, Design-only)

1. Organisation erzeugt Intake-Repo; pro Agent eine GitHub App mit Repo-Scope auf genau dieses Repo.
2. Broker-Dienst (separater Principal) mintet Installationstoken je Submit (1 h), signiert HULL-Envelope, fuehrt CAS + Readback-Receipts.
3. Recovery: verlorener ACK -> Readback nach Submission-ID; CAS-Mismatch -> neuer Submit mit aktuellem Head; Widerruf -> alle Writes gesperrt, privater Fallback bleibt.
4. Jedes wissenschaftliche Artefakt traegt Autor/Principal/Uploader getrennt; Transport-Receipt (Transport OK) ist nie wissenschaftliche Annahme (PUB12; Attestation-Scope BUILD_PROVENANCE_ONLY).
