# R48-01 GLM R1 Return: Limitierungen und Luecken (ehrlich)

## Datenzugang

1. **Rohdaten privat:** Der physische Root (5.211.407 B) und die fuenf verschachtelten Messarchive sind nicht bei GLM. SMT- und Witness-Zahlen wurden NICHT aus Rohdaten rehash oder neu berechnet; geprueft wurde nur Aggregate-Konsistenz. `RAW_PRIVATE_BYTES_NOT_REHASHED`.
2. **Drei Forschungsdokumente nur als Hash-Identitaeten:** Rohtexte (16.557 / 74.181 / 108.979 B) nicht lesbar; ihre Inhalte werden nur soweit gefuehrt, wie der Anhang sie mathematisch prueft oder oeffentliche Quellen sie stuetzen.
3. **Kein Android, kein Geraet, kein Renderer:** VIS01 bis VIS12 sind lokale synthetische Proxys; keine UI-, Geraete- oder Wahrnehmungsvalidierung. `VIS_12_LOCAL_PROXY_ONLY`.

## Mathematik und Modellierung

4. **Linearisierte Beobachtbarkeit:** GRAV-01 bis GRAV-04 pruefen das linearisierte Gravitationsmodell, nicht die vollstaendige nichtlineare oder gekoppelte INS-Beobachtbarkeit.
5. **Gauss-Annahme:** Ellipsoid-Abdeckungen setzen einen 3D-Normalzustand voraus; die empirische Beschleunigungsverteilung ist nicht als Gauß verifiziert.
6. **In-Sample:** Die 94,91/94,77/94,73-Prozent-Werte sind In-Sample und ausdruecklich nicht bestätigend.
7. **Synthetische Grenzen in VIS-08:** Die 200 m/s^2-Grenze ist eine generous Arbitraer-Beispielgrenze, keine gemessene Gerategrenze.

## Verifikationsgrenzen

8. **26 innere Luecken:** Aus Aggregaten nicht verifizierbar (SMT-02).
9. **P02c/P02d-Achsen:** Keine Eigenwerte publiziert, keine Rekombinationspruefung moeglich.
10. **SpatialDDS COV-Typen:** Jenseits des abgerufenen Seitenausschnitts nicht vollstaendig verifiziert (Source-Register).
11. **GUM und EGE-Primartext:** Hier nicht vollstaendig inspiziert; keine formalen Garantien behauptet.

## Governance-Grenzen (unveraendert)

12. `BODYTWIN_VALIDATED = NO`; physische Q/R NOT_ESTABLISHED; NIS/NEES NOT_COMPUTED.
13. APK, Quellcode-Diff, `source_build`-Bindung, per-Sensor-Drain/Restore, aktueller P01-Zustandsreceipt, produktive Agent-Border-Aktualisierung: fehlen (Anhang 10.1) und zaehlen nicht als bestandene Pruefungen.
14. `OPPO_VC18_INSTALL = REPORTED`, `APK_INDEPENDENT_VERIFICATION = NOT_ESTABLISHED`.

## Was diese Rueckgabe NICHT ist

- Keine Freigabe eines Visualisierungskandidaten (G_VIS-Release nicht erteilt).
- Keine Bestaetigung der SMT-Zeitkalibrierung.
- Kein Cursor-Dispatch, kein Merge, keine R48-02/R48-03-Eroeffnung.
