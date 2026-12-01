# 11_BODY_TWIN_CHECKPOINT_CANDIDATE — R47-08 (GLM-R1-Lane) — 2026-12-01

## Status

**R47-BT-SYM-CP-0001/r00 — PLANNED_NOT_BOUND.** Der Checkpoint wird erst nach R47-09-Adjudikation, vollständiger Materialisierung und unabhängiger Integritätsprüfung als gebunden klassifiziert. Dieses Dokument ist ein Kandidat, keine Bindung.

## Ableitungskette (mit Trennungsscharfe)

Physische Sensorbeobachtung (Originaldaten) → Referenzmetrologie (Kalibrierungsmodell, Messunsicherheit) → Zustandsschätzung (zeit- und korrelationsbewusste Fusion mit Unsicherheit) → **Gerätepose** (überprüfbare Position/Orientierung) → **BodyTwin-Modellkandidat** (gesondert zu validieren). Eine gemessene Smartphone-Orientierung ist noch keine validierte menschliche Körperhaltung (BT08-01: Trennungsregel vertraglich verankert; BT08-02: keine physische Aussage, `bodytwin_validated = false`).

## Anforderungsvertrag (BT08-01, 9 Pflichtfelder)

Koordinatenrahmen mit Transformationskette; feste On-Body-Platzierungsprotokolle; Beobachtbarkeit (Yaw/Pitch/Roll mit Entartungsbedingungen); propagierte Kovarianzen mit entfalteter Unsicherheit; unabhängige Referenztruth mit Grenzen (F4b/F4c); Synchronisierung mit Jitter-Bound; Heldout über Sitzungen/Personen/Geräte nur mit separater Einwilligung; Nullbedingungen und Verweigerungspfade; Datenschutz (keine Rohprivatdaten, public-safe Projektionen).

## F4b/F4c — Versuchsdesigns (NUR Design, NICHT ausgeführt)

- **F4b:** statische Multi-Orientierungsreferenz (bekannte Orientierungen, Wiederholbarkeit, Referenzsensor-Trace) — Stage0-Integritätsprüfung: Quelle/Build/Zeit/Seq/Drop-Checks.
- **F4c:** dynamischer Winkel-Rate-Zeit-Bezug (Ratenintegration gegen Referenz, Driftbudget).
- Beide: `execution = NOT_AUTHORIZED`; F5 nicht angetastet; NEW_PHYSICAL_CAPTURE = NO; ADB/APK = NO.

## Checkpoint-Restaurierung (BT08-02)

Replay: deterministischer Runner + Journal-Replay (SYS08-08/09); Rollback: byte-exakt wiederholbar (SYS08-09). Quelle mit erhaltenen Lücken: PHYSICAL_ROOT bleibt `SOURCE_GAP_PRESERVED` (R21/R47-00-OPPO-Originale nur per Hash referenziert; kein Re-Capture, keine Imputation, Physisches Root L0 nie umgeschrieben).

## Komponentenmatrix (Kandidat)

| Komponente | Status |
| --- | --- |
| PHYSICAL_ROOT | SOURCE_GAP_PRESERVED (nur Hash-Referenz) |
| MATHEMATICAL_FOUNDATION | SYNTHETIC_VALIDATED_SCOPED (Lineare-Orakel-Exaktheit 5,6e-16 mit neuen Seeds; Variabel-dt 2,2e-16) |
| SCIENTIFIC_SKILLS | RESEARCH_CANDIDATE (SO08-Fixturen; kein LLM-Claim) |
| TRUST_AND_CUSTODY | WITNESSED_SYNTHETIC (SYS08 in-process; echte HTTP/DB NOT_RUN) |

## Nächste Forschungspfade (Vorschlag für R47-09, nur Empfehlung)

1. Referenzmetrologie-Spezifikation für F4b (Referenzsensor, Platzierungsprotokoll, Unsicherheitsbudget).
2. Beobachtbarkeitsanalyse der Gerätepose unter Magnetometer-Entartung (Vorstudie, synthetisch).
3. Distinct-mechanics-NONE-Arm für SO08 (Fixtur-Schwäche CE-02 beheben).
4. Echte HTTP/SQLite-Replikation von SYS08 (CUR-03-Umfang).
