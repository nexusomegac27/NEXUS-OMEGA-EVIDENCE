# 07 EMB TASKS UND ORACLES (R48-08, 64 Designzeilen)

Kurzregister aller 64 Designs mit Erwartung/Orakel (ausfuehrliche observed-Werte im Runner-Output 09/10 und in 13).

| ID | Alias | Orakel (Kern-Erwartung) | Status (Final) |
|---|---|---|---|
| T-0001 | IN01 | R48_7_RET.run verfuegbar; RET-Run-SHA == 1c591c93... | LOCAL_SYNTHETIC_PASS |
| T-0002 | IN02 | Seal versiegelt vor Finalaudit, keine Lauf-2-Resultate, Margins drin | LOCAL_SYNTHETIC_PASS |
| T-0003 | IN03 | 8 Registerfelder vollstaendig, Produzent=Gutachter deklariert | LOCAL_SYNTHETIC_PASS |
| T-0004 | IN04 | Original hash-stabil, Revision append-only, Mutation abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0005 | IN05 | 14 Registry-Eintraege, 8 Felder, Negativkontrolle schlaegt an | LOCAL_SYNTHETIC_PASS |
| T-0006 | IN06 | platform-Werte gueltig, historisch = none | LOCAL_SYNTHETIC_PASS |
| T-0007 | IN07 | Versionsvektor 11 Komponenten, gemischte Versionen erkannt | LOCAL_SYNTHETIC_PASS |
| T-0008 | IN08 | vacuity->GAP, hartkodiert->INVALID, beobachtet->PASS | LOCAL_SYNTHETIC_PASS |
| T-0009 | MP01 | 6 Sensoren typisiert (type/unit/axis) | LOCAL_SYNTHETIC_PASS |
| T-0010 | MP02 | Replay identisch; 1e-6 erkannt, 1e-12 innerhalb | LOCAL_SYNTHETIC_PASS |
| T-0011 | MP03 | Kern pure; Adapter decken sensor-in und outbox | LOCAL_SYNTHETIC_PASS |
| T-0012 | MP04 | config-Konflikt blockiert wissenschaftliche Vergleiche, raw erlaubt | LOCAL_SYNTHETIC_PASS |
| T-0013 | MP05 | 5 sync_states, Provenienz + BACKLOG sichtbar | LOCAL_SYNTHETIC_PASS |
| T-0014 | MP06 | Profile vollstaendig; fehlendes Profil abgelehnt; DESIGN_ONLY | LOCAL_SYNTHETIC_PASS |
| T-0015 | MP07 | Scope-Upgrade abgelehnt; physisch NOT_EXECUTED | LOCAL_SYNTHETIC_PASS |
| T-0016 | MP08 | 11 Komponenten im Kohort; Outsider gezielt blockiert | LOCAL_SYNTHETIC_PASS |
| T-0017 | SY01 | Outbox+atomarer Empfaenger: APPLIED, effects=1, Digest wie X17 | LOCAL_SYNTHETIC_PASS |
| T-0018 | SY02 | REPLAY ohne neue Wirkung (effects invariant) | LOCAL_SYNTHETIC_PASS |
| T-0019 | SY03 | CONFLICT + Quarantaene, Effects-Zaehler invariante | LOCAL_SYNTHETIC_PASS |
| T-0020 | SY04 | Verlorenes ACK -> REPLAY, Readback verifiziert | LOCAL_SYNTHETIC_PASS |
| T-0021 | SY05 | Luecke registriert, kausale Sequenz device/boot/session | LOCAL_SYNTHETIC_PASS |
| T-0022 | SY06 | Restart ohne Verlust/Doppelwirkung; Exhaustion sauber abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0023 | SY07 | Migration byteidentisch; destruktiver Fallback sichtbar/verboten | LOCAL_SYNTHETIC_PASS |
| T-0024 | SY08 | Kausale Ordnung unangetastet bei vertauschten Upload-Zeiten; stale config denied | LOCAL_SYNTHETIC_PASS |
| T-0025 | SM01 | int64-ns string exakt; Float-Alias verlustbehaftet; nonfinite rejected | LOCAL_SYNTHETIC_PASS |
| T-0026 | SM02 | 4 Zeitbasen getrennt; Monotonie unangetastet | LOCAL_SYNTHETIC_PASS |
| T-0027 | SM03 | Batching veraendert Timestamps nicht; Luecken registriert | LOCAL_SYNTHETIC_PASS |
| T-0028 | SM04 | magnetisch vs. geografisch; Deklination nur geographic; unbekannt abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0029 | SM05 | X16-Zahlen exakt; Blindzone bestaetigt | LOCAL_SYNTHETIC_PASS |
| T-0030 | SM06 | konservative Fusion breiter; FCR-Proxy besser | LOCAL_SYNTHETIC_PASS |
| T-0031 | SM07 | Whiteness ok; NEES erkennt verstellte Referenz (16.5) | LOCAL_SYNTHETIC_PASS |
| T-0032 | SM08 | Rohdaten-Redaction Pflicht; Geraet bleibt PLAN | LOCAL_SYNTHETIC_PASS |
| T-0033 | BT01 | L0 append-only; DREAM-Write abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0034 | BT02 | simulated != observed; 5 Label-Klassen | LOCAL_SYNTHETIC_PASS |
| T-0035 | BT03 | Lineage-Pflichtfelder; fehlend abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0036 | BT04 | Fault injiziert; Gate-Blindzone dokumentiert; Reanchor nur mit abgesicherter Referenz | LOCAL_SYNTHETIC_PASS |
| T-0037 | BT05 | Anzeige zeigt build/contract/config/sync; kein Proxy-as-actual | LOCAL_SYNTHETIC_PASS |
| T-0038 | BT06 | Placebo-Signal 0.0; Alternativ-Signal 1.0 | LOCAL_SYNTHETIC_PASS |
| T-0039 | BT07 | identische Entscheidungen cross-target (innerhalb Toleranz); Geraet DESIGN_ONLY | LOCAL_SYNTHETIC_PASS |
| T-0040 | BT08 | kein CLINICAL-Claim; Rollback erhaelt Quelle byteidentisch | LOCAL_SYNTHETIC_PASS |
| T-0041 | AD01 | DFE/CIC/ECE Vertraege vollstaendig; Promotion manuell | LOCAL_SYNTHETIC_PASS |
| T-0042 | AD02 | EXPIRED ist kein PASS; Custody typisierte Luecke | LOCAL_SYNTHETIC_PASS |
| T-0043 | AD03 | vacuity->GAP; negatives Resultat gueltig | LOCAL_SYNTHETIC_PASS |
| T-0044 | AD04 | D4/D5 ohne Metareferenz = TYPED_GAP_AMBIGUOUS | LOCAL_SYNTHETIC_PASS |
| T-0045 | AD05 | ESNR-Inversion reproduziert; H-Vektor loest auf; keine Schwelle | LOCAL_SYNTHETIC_PASS |
| T-0046 | AD06 | Selektionsverzerrung sichtbar; FRR-W vs. naiv abweichend | LOCAL_SYNTHETIC_PASS |
| T-0047 | AD07 | kollektiv > individuell (gewichtet); AUTOMATIC_ADOPTION=NO | LOCAL_SYNTHETIC_PASS |
| T-0048 | AD08 | B0..B4 unter Cap; B4 ueber Cap dokumentiert; Revisionskette | LOCAL_SYNTHETIC_PASS |
| T-0049 | IP01 | W13: key-level geschuetzt, content-level Duplikat wirkt erneut | LOCAL_SYNTHETIC_PASS |
| T-0050 | IP02 | W14: CAS-los ueberschreibt (version 2) | LOCAL_SYNTHETIC_PASS |
| T-0051 | IP03 | W15: invalid manifest wird gespeichert | LOCAL_SYNTHETIC_PASS |
| T-0052 | IP04 | RET: 52/52 + 81/81, Run-SHA 1c591c93... reproduziert | LOCAL_SYNTHETIC_PASS |
| T-0053 | IP05 | abgelaufene Policy am Effektpunkt abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0054 | IP06 | CAS-Mismatch abgelehnt; Revocation; verlorenes ACK -> REPLAY | LOCAL_SYNTHETIC_PASS |
| T-0055 | IP07 | Manifest == aktuelle Bytes; Redaction nachvollziehbar | LOCAL_SYNTHETIC_PASS |
| T-0056 | IP08 | keine long-lived Write-Credentials auf Geraet; Digest-only | LOCAL_SYNTHETIC_PASS |
| T-0057 | CL01 | Mapping 52+81=133; keine Doppelzaehlung; R1/R2 ausserhalb | LOCAL_SYNTHETIC_PASS |
| T-0058 | CL02 | Pipeline + 2 Ablationen (Gate-off, Dedup-off) | LOCAL_SYNTHETIC_PASS |
| T-0059 | CL03 | SBOM deps=[]; Lane-eigen; Lizenz/Version dokumentiert | LOCAL_SYNTHETIC_PASS |
| T-0060 | CL04 | Holdout als typisierte Luecke (kein Fake-PASS) | LOCAL_SYNTHETIC_PASS |
| T-0061 | CL05 | 18 Felder, 7 Status; Beispiel-Receipts; invalid abgelehnt | LOCAL_SYNTHETIC_PASS |
| T-0062 | CL06 | Ledger 6 Kandidaten, final PENDING_R9 | LOCAL_SYNTHETIC_PASS |
| T-0063 | CL07 | gestufter Plan mit Operator-Autorisierung; CURSOR_ACTION=NONE | LOCAL_SYNTHETIC_PASS |
| T-0064 | CL08 | 0 Deploy/APK/CUSTODY; finale Uebergabe nur nach R9 | LOCAL_SYNTHETIC_PASS |

Witness-Checks (zusaetzlich): W16 (X16 exakt + Falsifizierung der Authentifizierungs-Lesart) und W17 (X17 exakt + Falsifizierung der Durability-Lesart). Alle Status LOCAL_SYNTHETIC_PASS; kein physischer oder LLM-Effizienzclaim (NOT_LLM_EFFICACY).
