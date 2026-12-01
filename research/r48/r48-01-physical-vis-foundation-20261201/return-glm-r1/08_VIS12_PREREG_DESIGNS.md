# R48-01 GLM R1 Return: VIS01 bis VIS12 als Prereg-Designs (VIS-01 bis VIS-12)

## Status und Abgrenzung

Alle zwoelf Designs sind als **lokale synthetische Proxy-Pruefungen** ausgefuehrt (`LOCAL_SYNTHETIC_PROXY_ONLY`). Es gibt keinen Renderer-Lauf, kein Android-Geraet, keine echte UI. Jeder Check besteht aus Renderer-Kandidat (falsche Variante), Falsifikator (Erkennung) und Positivpartner (korrekte Variante besteht). Deterministische LCG-Seeds (20261201 bis 20261204, 777/778).

| ID | Anhang-Design | Falsifikator (falsche Variante wird erkannt) | Positivpartner |
| --- | --- | --- | --- |
| VIS-01 | Zeitverschiebung | Arrival-Time-Rendering zeigt systematische Verschiebung (Mittel > 0,2 s) | Event-Time-Rendering: Verschiebung 0 |
| VIS-02 | Koordinatenfehler | Vertauschte Achsen brechen den Momentenvergleich (Abweichung > 50 Prozent) | Korrektes Rendering besteht |
| VIS-03 | Massstabsfehler | Skalierung k=2 wird durch Provenienz-Replay erkannt | 1:1-Rendering besteht |
| VIS-04 | Nichtbeobachtbarkeit | Behaupteter Yaw (Varianz 0, ESTIMATED) aus Gravitation wird geflaggt | Yaw bleibt UNKNOWN |
| VIS-05 | Kovarianzskalierung | Unskaliertes 1-Sigma als „95 Prozent" wird geflaggt (Faktor sqrt(7.8147)=2.7955) | Chi-Quadrat-skalierte Achse besteht |
| VIS-06 | Gemeinsame Fehlerquellen | Doppelt gezaehlte Evidenz schrumpft Achse um 1/sqrt(2), wird geflaggt | Dedup erhaelt Achse |
| VIS-07 | Fehlende Sensordaten | Stille Interpolation erzeugt 100 Samples statt 98, wird erkannt | Lueckenmarkierung besteht |
| VIS-08 | Physikalische Konsistenz | -1900.2 m/s^2 ohne Flag wird erkannt | Plausible Werte bestehen |
| VIS-09 | Visuelle Halluzination | Rekonstruktion ausserhalb der L0-Abdeckung (300..420 s gegen 0..119.68 s) wird geflaggt | Abgedecktes Fenster besteht |
| VIS-10 | Nullmodellvergleich | Anisotropie-Quotient trennt echte Struktur (>3) vom Nullmodell (<3) | Blinde Zuordnung korrekt |
| VIS-11 | Provenienz-Replay | Fake-Ereignis-ID 999 im Frame wird erkannt | Voll gebundenes Frame besteht |
| VIS-12 | Adoptionspruefung | Adoption ohne frisches gepaartes Audit wird blockiert | Adoption mit Audit erlaubt |

## Verbindung zu etablierten Verfahren

- VIS-10 folgt der Designvorlage der grafischen Inferenz (Buja et al. 2009: reale Plots zwischen Nullmodell-Plots, Rorschach-Protokoll).
- VIS-04/05/06 folgen dem „deterministic construal"-Einwand der Unsicherheitsvisualisierung (Wilke, Fundamentals of Data Visualization): Unsicherheit darf nicht als deterministisches Merkmal lesbar sein.

## Offene items (ehrlich)

- VIS-01 nutzt die im Anhang genannten Empfangsverzoegerungen bis ca. 1,28 s (P02b-d, ACC) nur als Motivation; die echten Ereigniszeiten sind privat.
- VIS-12 prueft die Prozessregel, nicht einen echten Audit-Ablauf.
- Alle zwoelf Proxys pruefen die Falsifikationslogik, nicht die visuelle Wahrnehmung; letztere ist Gegenstand von R48-3 (ungeoeffnet).
