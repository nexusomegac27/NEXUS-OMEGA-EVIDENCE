# 16 DO NOT IMPLEMENT & NEXT HANDOFF (R48-04, GLM R1)

## A. DO NOT IMPLEMENT (bindend bis zur AXIOM-Adjudikation)

1. **Keine Produktionseinfuehrung von NEXUS-IAP V0.1** auf Basis dieser Rueckgabe: alle PUB-Ergebnisse stammen aus einem lokalen Mock mit synthetischen Credentials. Vor jedem Live-Betrieb sind echte Doc-Checks, eine separate Sicherheitspruefung und eine Operator-Freigabe noetig.
2. **Keine Branch-/Pfad-Scoped-Tokens behaupten oder einbauen:** GitHub App Installationstoken sind Repo- und Berechtigungs-, nicht Branch-/Pfad-scoped (Quelle S04). Architecturen, die Branch-Isolation vom Token erwarten, sind ungueltig.
3. **Keinen Auto-Start / keine Registry-Mutation:** automation_active bleibt false (Registry 4f3d15b8); kein Cursor-Dispatch, kein ADB/Device/APK/WWW-Write, keine Registrierungs- oder Berechtigungs-Aenderung.
4. **Keine Uebernahme der frozen Verdicts als neue Wahrheit:** AUTOMATIC_ADOPTION NO; X0003-Labelkorrekturen bleiben prospektiv und brauchen ein separates Label-Audit; keine Holdout-Behauptung aus exponierten Varianten.
5. **Keine physischen Schluesse aus dieser Rueckgabe:** physischer Root NICHT_ACCESSED; Q/R, NIS/NEES, BODYTWIN bleiben NOT_ESTABLISHED; kein neues Capture.
6. **Kein Clipping bei Conformal k>n:** Enthaltung oder explizit unbeschrinkaet; Clipping reproduziert den X0002-Defektklasse-Fehler.
7. **Keine float32-Absolute-Speicherung von ns-Zeitstempeln** in Messketten: relative Integer-Subtraktion ab Anker; float32-Labels sind Defektanzeige.
8. **Kein Trust von Aufrufer-Flags ohne HULL-Signatur** und keine Private-Daten-Projektion ohne Allowlist + unabhaengige Pruefung; Draft-PR als oeffentlich behandeln.

## B. NEXT (R48-05 Handoff, PLANNED_NOT_ISSUED)

- **Gate:** R48-05 (Nulls/Falsifikation) wird erst nach der AXIOM-Adjudikation von R48-04 kommissioniert; diese Lane stellt keinen Dispatch.
- **Empfohlene R48-05-Fokusse (Vorschlag, keine Anweisung):**
  1. Falsifikationsversuche der B2-Semantik: neue Mutantenklassen ausserhalb der 7 R48-2-Klassen (insbesondere kombinierte Transform-/Text-Anker-Faelle) und ein echtes Raster-Kreuzvaliderungslauf mit mindestens zwei Renderern.
  2. Unabhaengiges Holdout in Operator-Custody fuer die IOSO-Batterie (NOT_ESTABLISHED_INDEPENDENT_CUSTODY schliessen).
  3. Metrologie: echte Referenzdaten gegen den DESIGN_ONLY_NOT_RUN-Referenzplan (6 +/-g-Lagen) und ein Allan-/Nichtstationaritaets-Protokoll ohne Lueckenreparatur.
  4. IAP: Security-Review des Broker-Designs (Envelope, CAS, Readback) und eine dokumentierte, von der Adjudikation getrennte Autor-Identitaetsloesung.
- **An ADJUDIKATOR zu pruefen:** Run-SHA bce83685b9e8ddb3d47b790f3e05657d9b81d4dc563cda8f4bac71dd28eb0316 (59/59), Retention 103/103 mit Run-SHA 6020109611008650a022d01367e2e950f552150754aef86d4a69a3b3cab7088a, Witness-Reproduktionen X0001-X0004, PUB-Mock-Receipts, die 8 Negatives und 8 Gaps in 15.

## C. Ehrliche Zusammenfassung des Befundwerts

- Stark: quellenexacte Intake-Kette (Order 9/9, Witness 4/4), reproduzierte Retention ohne Evaluator-Change, X0001-Reparatur als ausfuehrbare Guard-Semantik, X0002-Flaeche mit exakter Verhaeltnismetrik, geschlossene mkCheck-Defektklasse (Kannarie), vollstaendiger Mock-Vertrag fuer IAP.
- Begrenzt: kein echtes Raster, keine physischen Daten, keine Primarreferenzen (NIST/BIPM blockiert), keine Holdout-Custody, Modellidentitaet nur deklariert.
