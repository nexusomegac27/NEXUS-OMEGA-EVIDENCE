# R48-01 GLM R1 Return: DO-NOT-IMPLEMENT-Register

Register von Aussagen und Bausteinen, die ausdruecklich **nicht** implementiert, uebernommen oder promoviert werden duerfen (Stand dieser Rueckgabe).

## Aus den Forschungsdokumenten (nur Prinzipien, keine Garantien)

1. **Puffin-World-Gravitation als Yaw-Quelle:** Verboten als vollstaendiger Orientierungs-Constraint; Rang-2-Argument (GRAV-01 bis GRAV-03). Nur Roll/Pitch-Anteil ist beobachtbar.
2. **Unmittelbare Ableitung von R aus Modellfehlern/Residuen:** Nur mit explizitem Messmodell `z = h(x) + eps` und begruendeter `R = Cov(eps)`; keine Ableitung aus Modellvertrauen, Medianfehlern oder plausiblen Skeletten.
3. **Unabhaengigkeitsannahme gemeinsamer KI-Ausgaben:** Geometrie-, Dynamik- und Orientierungsausgaben aus denselben Bildern duerfen nicht als unabhaengig behandelt werden (FUS-02 bis FUS-04).
4. **RFC-7459-Achsenformel als gemeinsame Ellipsoidskalierung:** Nur mit Verteilungs- und Unabhaengigkeitspruefung; Negativkontrolle COV-04.
5. **EGE-Formalgarantien:** EGE-Primartext nicht vollstaendig verifiziert; nur Forschungsprinzipien (frische gepaarte Audits, geschuetzter Prior-Baseline), keine Theoremkonformitaet behaupten.

## Aus dieser Rueckgabe (Bewusstseinsgrenzen)

6. **VIS01 bis VIS12:** sind Falsifikationsdesigns, keine fertigen Renderer-Features; kein Produktions-Renderer auf dieser Basis freigeben.
7. **Covariance Witness 001:** ist deskriptive Aggregate-Konsistenz, keine Kalibrierung; nicht als Sensor- oder Koerperunsicherheitsquelle verwenden.
8. **In-Sample-Abdeckungen:** niemals als Kalibrierungsnachweis zaehlen.
9. **50ms-Pilotgrenze:** nicht nachtraeglich lockern, damit Sessions bestehen.
10. **Issue-#56-Lane:** nicht mit dieser Lane verschmelzen, nicht als Verifizierung dieser Lane zaehlen.

## Implementierungsverbote (Scope)

11. Kein writes in Custody, kein Merge, kein Cursor-Dispatch, keine R48-02/R48-03-Eroeffnung durch Experten.
12. Keine `source_build`-Bindung erfinden, keine APK-/Build-Behauptungen ohne Artefakte.
13. Keine physischen Messungen oder Geraetezugriffe durch GLM (`PHYSICAL = NOT_AUTHORIZED` fuer Experten).
