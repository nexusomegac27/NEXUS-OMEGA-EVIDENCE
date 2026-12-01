# R48-01 GLM R1 Return: Modulvertraege

## FW (Framework)

- Reine Funktionen; keine E/A, kein Netzwerk, keine Umgebungszufaelligkeit.
- Typisiertes Check-Schema: `id, module, title, predicate, result (PASS|FAIL|NOT_VERIFIABLE), detail`.
- Literale: `CLAIM_CEILING=C1_DESCRIPTIVE_ONLY`, `CLAIM_PROMOTION=NO`, `TRUTH_AUTHORITY=NONE`, `CUSTODY_WRITES=0`, `FORMAL_CREDIT=NONE`.
- Kein Cursor-Dispatch, kein Merge, R47-10 bleibt SUPERSEDED.

## INT (Intake)

- Anhang-Identitaet ist unabhaengig verifiziert; Root- und Dokumentidentitaeten werden nur referenziert.
- Trennung: AXIOM-Befund (referenziert) vs. GLM-Befund (unabhaengig berechnet).

## GRAV (Gravitationsbeobachtbarkeit)

- Beobachtungsmodell: kleine SO(3)-Stoerung `delta_theta`, Gravitationsrichtung im Koerperframe `g_b = R^T e_z`, Linearisierung `delta_g = [g_b]_x delta_theta`.
- Behauptungen: `rank([g_b]_x) = 2`, `ker([g_b]_x) = span(g_b)`, Rotation um die Gravitationsachse bleibt unsichtbar (Toleranzen 1e-10 respektive 1e-12).

## COV (Kovarianz und Ellipsoide)

- Regularisierte untere unvollstaendige Gammafunktion `P(3/2, x/2)` fuer die Chi-Quadrat-CDF mit 3 Freiheitsgraden; Quantil per Bisektion.
- Achsenformel `a_i = sqrt(chi2_{3;0.95} * lambda_i)`; Gegenprobe: per-Achsen-95-Prozent-Box ergibt unter Unabhaengigkeit nur `0.95^3 = 0.857375` gemeinsame Abdeckung.
- In-Sample-Abdeckungen sind deskriptiv und werden nie als Kalibrierungsbestaetigung gezaehlt.

## FUS (Fusion, doppelte Evidenz)

- Bayesianisches updates: Prior-Varianz 1, Beobachtungsvarianz 1.
- Eine Beobachtung: 0,5. Doppelte identische Evidenz (naiv): 1/3, ungueltig. Dedup: 0,5. Zwei unabhaengige Beobachtungen: 1/3, zulaessig.
- Korrelationskontinuitaet: `var(rho) = 1/(1 + 2/(1+rho))`, rho->1 fuihrt auf das Dedup-Limit 0,5.

## VIS (VIS01 bis VIS12)

- Lokale synthetische Proxy-Pruefungen der zwolf Anhang-Designs; jede besteht aus Renderer-Kandidat, Falsifikator und Positivpartner.
- Status: `LOCAL_SYNTHETIC_PROXY_ONLY`, keine Geraete-, Android- oder Renderer-Validierung.

## WIT (Witness-Aggregate)

- Physical Covariance Witness 001: Achsen aus publizierten Eigenwerten reproduzierbar (Toleranz 5e-10); Scope bleibt Streuung der Beschleunigungswerte, keine Positions- oder Haltungsunsicherheit.
- `AGGREGATE_CONSISTENCY_ONLY`: Rohdaten sind privat, keine Neuberechnung.

## SMT (Kantenluecken-Gate)

- Gate-Logik ueber publizierte Lead/Inner/Trail-Werte je Session; Pilotgrenze 50 ms; Ergebnis 0/4.
- Gesamtzahl 26 innerer Luecken: `NOT_VERIFIABLE_FROM_AGGREGATES` (nur Session-Maxima publiziert).

## GATE (G_VIS)

- `G_VIS_release = G_FUS AND G_SO AND G_AB AND G_AUTH AND G_VIS`; notwendig, nicht hinreichend.
- Blockierter Visual-Lane stoppt SMT-, Agent-Border- und Fusions-Lanes nicht.

## EVID (Evidenzklassen)

- OBSERVED nur bei L0-Bindung; ESTIMATED mit expliziter Unsicherheit; SIMULATED fuer generativ/modelliert; UNKNOWN sonst.
- Promotions-Schutz: UNKNOWN darf nicht unbemerkt zu OBSERVED werden; Rendering hat keine Schreibautoritaet ueber L0 oder Posterior.
