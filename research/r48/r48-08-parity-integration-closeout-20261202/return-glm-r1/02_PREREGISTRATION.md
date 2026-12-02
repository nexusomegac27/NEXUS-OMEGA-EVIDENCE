# 02 PREREGISTRATION (R48-08, Lane GLM R1)

Praeregistrierung vor der Ausfuehrung, konsolidiert nach Lauf 1 (Konstruktionstest) und vor dem Finalaudit (Lauf 2). Design-IDs und Titel exakt aus Order 03_TEST_MATRIX.json (64 Eintraege, R48-08-T-0001..0064/r00).

## Familien und Erwartungen (je 8 Designs)

- IN01-IN08 Unabhaengigkeit/Integration: Parent-Verifikation, First-Judgment-Seal, Expositionsregister, append-only Dissent, Registry (14 Eintraege, 8 Pflichtfelder), Plattform-N/A-Review, Versionsvektor, Evaluatior mit Negativ-Orakel (vacuity -> GAP, hartkodierte Praedikate -> INVALID).
- MP01-MP08 Smartphone-Paritaet: Sensor-Inventar (6 Typen mit Einheiten), Golden-Fixtures (3) mit Toleranzvertrag abs 1e-9, Kern/Adapter-Trennung, Versions-Konflikt-Gate (config-Verschiedenheit blockiert wissenschaftliche Vergleiche, Rohdatensammlung bleibt erlaubt), sync_state-Menge (5 Werte) mit Provenienz-Anzeige, Geraeteprofile (2 autorisierte Kandidaten, DESIGN_ONLY), Scope-Trennung Emulator/Geraet, ein Release-Kohort (11 Komponenten) mit gezielter Blockierung.
- SY01-SY08 Synchronisation: Durable Outbox + atomarer Empfaenger, REPLAY ohne neue Wirkung, CONFLICT mit Quarantaene, verlorenes ACK -> verifizierter Readback, Out-of-Order/Luecken (kausale Sequenz je device/boot/session), Restart/Storage-Exhaustion, nicht-destruktive Migration v1->v2 mit byteidentischem Rollback, kausale Ordnung unabhaengig von physischen Upload-Zeiten + Config-Expiry.
- SM01-SM08 Sensorik/Metrologie: int64-ns als Dezimalstring (Float-Alias nachweislich verlustbehaftet, nonfinite JSON rejected), vier Zeitbasen getrennt, Batching veraendert Event-Timestamps nicht, Frames/Einheiten/magnetisch vs. geografisch Nord (Deklination 3 Grad nur im geographic-Zweig), X16-Referenzintegritaet (hohe/tiefe NIS), konservative Fusion bei unbekannter Korrelation, Whiteness/NEES/Beobachtbarkeit, Power/Thermal/Privacy mit Redaction-Pflicht.
- BT01-BT08 BodyTwin: L0-Immutability mit DREAM-Trennung, 5 Label-Klassen (simulated != observed), Lineage-Pflichtfelder, synthetischer Sensorfault + Reanchor (X16-Lektion: Gate allein ist keine Referenzauthentifizierung), Anzeige vs. Proxy, Null-Modell, Golden-Replay kreuz-Target (innerhalb Toleranz), kein klinischer Claim + Rollback erhaelt Quelle.
- AD01-AD08 ADGM/EMB/DREAM/Harvest/Kollektiv: DFE/CIC/ECE-Vertraege, EMB-TTL (EXPIRED ist kein PASS) + Custody NOT_ESTABLISHED, Vacuity -> GAP und gueltige negative Resultate, D0-D6 mit D4/D5-Typisierungsluecke, ESNR-Inversion (94.99 vs. 0.75) vs. H-Vektor (Vektor loest Inversion auf, kein universeller Schwellwert), verzögerte Labels + Selektionsverzerrung (HLR/FRR-W getrennt), individuell vs. kollektiv (gewichtet, heterogen; AUTOMATIC_ADOPTION=NO), B0-B4-Kosten unter Cap 2.0 mit praeregistrierten Margins + Revisionskette mit prev-Hash.
- IP01-IP08 Publikationsintegritaet: W13/W14/W15-Reproduktion auf quellenexakter makeGuard-Klasse (Quellhash 7a8eaee2...), X01-X12-Retention via RET-Phase, Policy/principal/expiry am Effektpunkt, concurrent CAS + Revocation + verlorenes ACK, Manifest == aktuelle Bytes + Redaction, privater Return-Pfad mit Digest-only-Secretvergleich.
- CL01-CL08 R9-Closeout: R1-R7-Regressionsmapping (52+81=133, keine Doppelzaehlung; R48-5 in R48-6 enthalten), integrierte Pipeline + 2 Ablationen, SBOM (deps=[]), Holdout als typisierte Luecke, Parity-Receipt-Schema (18 Felder, 7 Status), R9-Kandidatenledger (6 Eintraege, final PENDING_R9), gestufter Cursor-Plan, keine vorzeitige Produktion.

## Seeds, Orakel, Kontrollen

- Seeds (lane-LCG): 480801 (Golden-Fixtures), 480802 (NIS-Sequenz SM07), 480803 (BT06), 480804 (AD06-Sampling).
- Jedes Design fuehrt echte Berechnungen oder Strukturpruefungen im Runner aus; Expected kommt aus dem Design bzw. Order-Ankern, Observed wird berechnet. Hartkodierte PASS sind verboten (IN08 Negativ-Orakel).
- Positivkontrollen: X16-/X17-Zahlen exakt aus Order 04_DEV_WITNESS.py; R48-7-Retention mit Run-SHA-Anker 1c591c93...
- Negativkontrollen (Auswahl): fehlendes Registry-Feld (IN05), Toleranzverletzung 1e-6 (MP02), Scope-Upgrade-Versuch (MP07), Dedup-off-Ablation (CL02), CAS-Mismatch (IP06), Redaction-Pflicht (SM08), ungueltiger Status im Parity-Receipt (CL05).

## Reparatur-Politik

- Lauf 1 ist Konstruktionstest: Konstruktionsdefekte der Batterie werden identifiziert, dokumentiert und repariert; Inhaltliche Erwartungen werden nie an Resultate angepasst, nur Klarstellungen der Erwartungsformulierung sind erlaubt (jede Aenderung einzeln in 03 und 11 protokolliert).
- INDEPENDENT_FIRST_JUDGMENT_V1: Erstbeobachtung wird versiegelt (03), danach Finallauf; der Finalrunner enthaelt das Seal als Konstante.
- Nicht Ausfuehrbares (physische Geraete, externe Scorere, echter Geraetevergleich) erhaelt explizit DESIGN_ONLY/NOT_RUN/BLOCKED, niemals PASS.
