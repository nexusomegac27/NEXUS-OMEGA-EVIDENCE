# 05_ENERGY_PROXIMITY_PROTOCOL · R51.3 Experten-Return

Status: **DESIGN_ONLY · EVIDENZ = NULL · NOT_RUN**

Dieser Abschnitt enthält absichtlich keine Inhalte, die als Messung, Zustandsgröße oder Gerätebezug gelesen werden könnten. Es gab hier: keinen Gerätezugriff, keine Energie-, Spannungs- oder Strommessung, keine Fernabfrage, keine Autorisierung für eine solche. „MEASURED_ENERGY = NOT_ESTIMABLE“ bleibt die tragende Wand.

Was der Auftrag für eine spätere, isolierte Ausführung vorsieht (unverändert als Entwurf übernommen, null Evidenz):
1. Proximale Größe nur über einen vorab registrierten, getrennten Messkanal mit eigener Kalibrierkette erfassen.
2. Jede Nähe-Schätzung mit Nullmodell (Platzhalterkanäle, vertauschte Kanäle, verschobene Zeitachsen) konfrontieren; ohne bestehendes Nullmodell → UNKNOWN.
3. Nähe-Differenzen erst nach Vorwissen-Freeze auswerten; Schwellen vorab einfrieren; keine nachträgliche Optimierung eines Grenzwerts (Übernahme verboten, F51-Konvention).
4. Ergebnisstufen: OBSERVED nur mit Duplikatmessung und dokumentierter Unsicherheit; sonst SUSPENDED oder UNKNOWN.

Nächste zulässige Handlung auf diesem Feld: keine (keine Autorisierung, keine Instrumente). Alle Physik-Posten aus R51_2 bleiben DESIGN_ONLY; „PHYSICAL_DUAL_TWIN_TEST = NOT_RUN“, „ABSOLUTE_CALIBRATION = NOT_ESTABLISHED“ werden ungeändert übernommen.
