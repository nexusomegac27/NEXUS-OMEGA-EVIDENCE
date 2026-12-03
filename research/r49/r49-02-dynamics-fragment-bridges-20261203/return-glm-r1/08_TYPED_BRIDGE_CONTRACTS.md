# R49-02 Return: Typisierte Brueckenvertraege (08, Receipts BR01-BR08)

Alle acht Checks: PASS, davon BR04 und BR05 als TYPED_PASS.

## Ergebnisse

- BR01 (B1 dimensional): Varianz konstant 0, alternierend 0.75 (bei delta=1); der Adapter meldet nur die obere Schranke Cov<=delta^2 I. Falsifikator: jede behauptete eindeutige Q wird abgelehnt. Korrektur: der Testvektor wurde auf sqrt(0.75)-Amplitude gesetzt und mit approx geprueft, um Gleitkomma-Restfehler zu vermeiden.
- BR02 (B2 First-Passage): geordnete Bewertung mit Stoer-Onset unterscheidet sich von Durchschnitts-T-Ersetzung. Korrektur des Entwurfs: mit identischen Exit-Raten in beiden Zustaenden war F zwingend identisch (die Gesamtmasse zerfaellt in beiden Faellen mit 0.8 pro Schritt); erst asymmetrische Exit-Raten (r0=[0.08,0.01], rf=[0.01,0.08]) machen den Unterschied messbar. Durchschnittsersetzung abgelehnt.
- BR03 (B3 Dwell): mu*exp(-a*tau)=0.729 begrenzt die Rekurrenz (V nach 150 Schritten ca. 2e-21), 1.141 mit kurzer Dwell waechst unbegrenzt (ca. 4e8). Korrektur: Schrittzahl 150 statt 100, damit der divergente Zweig die 1e6-Schwelle sicher ueberschreitet.
- BR04 (B4 Envelope, TYPED): Envelope kann unter Reset-Politik nicht-monoton sein; sup nur nach gepruefter Schachtelung, sonst typed empty/unknown.
- BR05 (B5 Vektor-Envelope, TYPED): Pareto-Region statt Skalarsumme; Skalarisierung mischt inkompatible Einheiten und zerstoert Dominanzinformation.
- BR06 (B6 Propagation): Korrelationsannahme veraendert das F_H-Intervall; Unabhaengigkeit ist nicht automatisch.
- BR07 (B7 Einheiten): Einheiten-/Semantikmutation (rad vs deg) wird vom Bruecken-Orakel abgelehnt.
- BR08 (B8 Ablation): ohne B1-Korrektur ackumuliert Bias auf Residual 0.25, mit getrenntem Bias-Term bleibt der Fehler gebunden. Gematchte Eingaben; Bias ist kein Varianzproblem.

## Brueckenstatus

Verifiziert: B1 (Schranke), B2 (Ordnung), B3 (Dwell), B6 (Propagation), B7 (Einheiten), B8 (Ablation). Typisiert ohne Zahlenanspruch: B4, B5. Alle Bruecken sind als Instanzaussagen auf den hier verwendeten Modellen gueltig, ohne Universalspruch.
