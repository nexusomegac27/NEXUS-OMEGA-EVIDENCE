# R48-07 ACTUAL VISUAL OUTPUTS (Lane GLM R1)

Datum: 2026-12-02. Alle Ausgaben sind ASCII-Konsolen- bzw. Runner-Outputs aus Lauf 2. Kein Bild, kein Screenshot, keine externe Visualisierung (Raster: NOT_RUN_RESOURCE, siehe 15).

## NS06: Reanchor mit Gate (12 Grad Ausgangsfehler, K=0.8)

```
step  err_deg   NIS     gate
----  -------  ------  -----
  0    12.000    -      -
  1     2.400  28.800  TRIP
end    2.400   28.800  TRIP   |  improvement = 80.0%  |  NIS 28.800 > 3.841 (df=1)
```

## NS05: Reanchor ohne Gate (Gegenprobe)

```
step  err_deg
----  -------
  0    12.000
end    18.400   |  ohne Gate: Bias wird gelernt, Verschlechterung +6.4 Grad
```

## NS03: Controlled-Dreaming-Fruehwarnung

```
drift trace (seed 480702)
s1  s2  s3  s4  s5  s6  s7  s8
.   .   .   .   +   +   #   DETECT
detect_step = 8   FRR = 0.000   (kumulative Driftsummen-Regel)
```

## NS04: Kollektiv vs Individuell

```
quality_individual  = 74
quality_collective  = 70
gap                 = 4   (< 5, Orakel erfuellt, ehrlicher Befund: kollektiv nicht besser)
```

## CF01: Fusion-Richtungsanker

```
             Lane (480720)   AXIOM-Witness
weak  delta   +21.82 pp       +26.21 pp    Richtung: OK
strong delta   -3.11 pp        -9.70 pp    Richtung: OK (kein Zahlenzwilling)
```

## CF06: False-Coverage-Rate

```
naiv   0.388   |  joint  0.267   |  CI  0.033
```

## DR03: Evaluationsbedarf

```
structured :   31 evals
random     :  700 evals
ratio      :  ~22.6x weniger (strukturiertes Sampling)
```

## SM08: Grenzfall K -> 1

```
K      rest_err_deg
0.5    6.10
0.8    2.40
0.9    2.40
0.95   2.90
0.99   2.90  (Analytischer Grenzwert 2.9 Grad)
```

## W13-W15: Guard-Gegenproben (R48-6-Guard-Klasse, quellenexakt)

```
W13 identical repeat : key=BLOCKED  content=APPLIED   generations=[1,1,2]  (Defekt: content-level Duplikat wirkt erneut)
W14 overwrite no CAS : APPLIED  version=2                              (Defekt: CAS-loses Ueberschreiben)
W15 invalid manifest : STORED                                                     (Defekt: invalid wird gespeichert)
```

## Retention R01

```
R48-6 runner in-process : 81/81 PASS
run_sha                 : ce8d394fcf589145c7e110bbdf2106eeff62ecf5f95345ac8675973048bb07e7
status                  : EXACT MATCH
```

## Raster-Hinweis

Ein visuelles Raster (Heatmap der Driftstufen D0-D6 ueber alle 48 Designs) wurde als Design dokumentiert, aber NICHT ausgefuehrt: NOT_RUN_RESOURCE (Render-Budget dieser Umgebung). Die Zahlen liegen vollstaendig in 10_PAIRED_METRICS_COST_AND_RUNS.json.
