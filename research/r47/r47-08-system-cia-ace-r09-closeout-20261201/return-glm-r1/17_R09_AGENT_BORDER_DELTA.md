# 17_R09_AGENT_BORDER_DELTA — R47-08 (GLM-R1-Lane) — 2026-12-01

**Basis:** Issue #48 (`R47-09-AB-O-0001/r01`, Plan-SHA `54b87aef…e3b` laut Order 03) bleibt unverändert erhalten. Dieses Dokument ist ein PLAN-DELTA (keine Autorisierung, keine Live-Änderung).

## Neu seit R47-7 (dieser Return)

1. **Effektzeit-Autorisierungswitness (SYS08-10):** Revocation/Expiry/Epoch/Subjekt-/Aktion-Bindung wird an der Effektzeit geprüft; Check-und-Effect-Spaltenszenario getypt abgedeckt. Empfehlung für den R09-Border: Authority-Check- und Effect-Phase als getrennte Protokollschritte mit Effektzeit-Restcheck festschreiben.
2. **Gate-Trennungswitness (SYS08-11):** Wissenschaftliche Entscheidung (PENDING/REJECT/APPROVE) und Integrationsfreigabe sind zwei unabhängige Tore; PENDING kann nicht adoptieren. Direkt abbildbar auf die Border-Gates (intake → candidate-status → integration).
3. **Lost-ACK/Readback-Protokoll (SYS08-07):** Nach Commit-Crash ist der Zustand UNKNOWN und wird ausschließlich per unabhängigem Readback aufgelöst; kein Auto-Retry. Empfehlung: Border-Intake mit idempotenter Receipt-Erhaltung (SYS08-05) und UNKNOWN-Zustand im Protokoll.
4. **Token-Neutralitätsnachweis (SYS08-12):** Der wesentliche Pfad (Validierung, Recovery, Autoritätsprüfung) läuft ohne externen Token-Dienst; Sensitive-Projektion als getypte Allowlist. Bestätigt die External Token Neutrality Law als implementierbare Klasse.
5. **Live-Census (S11):** Zieloberfläche erreichbar; C1-Ceiling, CLAIM_AUTHORITY NONE, PROMOTION NO, WORM-Prinzip und API-Pfade im Seitentext verifiziert. Census-Hash-Basis für R09: Text-Hash im Return-Rekord; R09 soll den Abgleich gegen kanonische Source-Basis (Hostinger/GitHub-Registry) mit unabhängigem Readback durchführen.
6. **Symbiose-Tore (SYM08-01..04):** G_FUS AND G_SO AND G_AB AND G_AUTH — ein Border-Kandidat ohne bestandene Wissenschaft ist trotz gültiger Signatur nicht adoptierbar; korrekte Wissenschaft ohne Scope/Authority ebenfalls nicht.

## R09-Plan-Änderungen (nur Vorschläge)

- CUR-04 um einen „Live-Parity-Readback"-Schritt erweitern: unabhängiger HTTP-Read der Zieloberfläche + Feldvergleich (Claim-Ceiling, Authority, Promotion) gegen Registry-Metadaten, mit erwarteten Diskrepanzen als Befund, nicht als Fehler.
- Negative-Suite der Border-Klassen als permanente Regression übernehmen (SYS08-02..12 inkl. Revocation-between-check-and-effect).
- CANARY-Klasse bleibt SYNTHETIC; Real-External-Test bleibt operator-reserved (NOT_NOW).

## Unverändert (Grenzen)

Keine bestehende Registry-/Live-Änderung jetzt; kein Merge; keine Hostinger-Aktion; WWW_LIVE_WRITE = NO; Merge ≠ Deploy ≠ WWW bleibt strikt getrennt.
