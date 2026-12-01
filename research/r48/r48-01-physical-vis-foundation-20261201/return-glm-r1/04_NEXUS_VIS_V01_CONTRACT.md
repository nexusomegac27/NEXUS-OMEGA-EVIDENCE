# R48-01 GLM R1 Return: NEXUS-VIS V0.1 Vertrag und G_VIS

## 1. Arbeitsbezeichnung und Zweck

**NEXUS-VIS: Visual Integrity and Scientific Representation** (V0.1, Forschungskandidat).
Zweck ist nicht schoene Bilder, sondern eine zusaetzliche wissenschaftliche Kontrollinstanz: Visualisierung muss zusaetzliche Widersprueche zwischen Zustand, Evidenz und Darstellung auffindbar machen. Die Matrix-Metapher bleibt fiktional und wird in fuenf ueberpruefbare Faehigkeiten uebersetzt (Anhang, Abschnitt 4.1).

## 2. Verarbeitungspipeline (Leserichtung, keine Rueckschreibung)

```
L0 Originalereignisse (immutable)
  -> abgeleitete typisierte Zustaende (explizite Unsicherheit)
  -> Renderer
  -> unabhaengiger Audit (Frame/Zeit/Einheiten/Herkunft/Unsicherheit)
  -> typisiertes Display-Urteil
```

- Der Renderer besitzt keine Schreibautoritaet ueber L0 oder den wissenschaftlichen Posterior (EVID-04).
- Rohtext, Replay und alternative Hypothesen bleiben sichtbar.

## 3. Vier visuelle Evidenzklassen

| Klasse | Bedingung | Beispiel |
| --- | --- | --- |
| OBSERVED | direkte L0-Bindung | ACC/GYRO-Ereignis, Geraeteinformation |
| ESTIMATED | mathematisch abgeleitet, explizite Unsicherheit | Kovarianz-Ellipsoid |
| SIMULATED | generativ oder modelliert | Koerperrekonstruktionshypothese |
| UNKNOWN | nicht beobachtbar, fehlend, nicht referenziert | absoluter Yaw ohne Referenz |

Eine generative Komponente darf UNKNOWN nicht unbemerkt in OBSERVED verwandeln (EVID-02); fehlende oder veraltete Werte werden nicht in gemessene geglaettet (EVID-03).

## 4. G_VIS als fuenftes Gate

```
G_VIS_release = G_FUS AND G_SO AND G_AB AND G_AUTH AND G_VIS
```

- G_FUS: mathematische und physikalische Modellgueltigkeit.
- G_SO: wissenschaftliche Faehigkeit und Wissenstransfer.
- G_AB: Evidenzintegritaet und Vertrauensgrenze.
- G_AUTH: tatsaechliche Autorisierung.
- G_VIS: visuelle, zeitliche und raeumliche Repraesentationsintegritaet (neu).

Eigenschaften (ausfuehrbar geprueft, GATE-01/02):

1. Die Konjunktion ist **notwendig, nicht hinreichend**: Unabhaengigkeit und Aussagekraft der einzelnen Verfahren sind eigener Forschungsgegenstand.
2. **Lane-Unabhaengigkeit:** Ein blockierter Visual-Claim stoppt SMT-, Agent-Border- und Fusionslanes nicht.

## 5. Abgrenzungen (keine Ansprueche)

- Kein visuelles Erscheinungsbild ist unabhaengige Evidenz.
- Kein Rendering erzeugt Messunsicherheit; Unsicherheit kommt aus dem Messmodell (`z = h(x) + eps`, `R = Cov(eps)`, GUM-Methodik), nie aus Modellvertrauen, Medianfehlern oder plausiblen Skeletten.
- BODYTWIN_VALIDATED = NO bleibt; physische Q/R, NIS/NEES sind NOT_ESTABLISHED beziehungsweise NOT_COMPUTED.

## 6. Status

`NEXUS_VIS_V01 = RESEARCH_CANDIDATE_BOUND` (Operator-Anker, Issue #55). Diese Rueckgabe bindet den Vertrag ausfuehrbar in die Pruefungen GATE-01/02, EVID-01 bis EVID-04 und VIS-01 bis VIS-12 ein und beansprucht keine Freigabe.
