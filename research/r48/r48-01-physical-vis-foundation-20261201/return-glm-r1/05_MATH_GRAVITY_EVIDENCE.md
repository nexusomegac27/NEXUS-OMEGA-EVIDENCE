# R48-01 GLM R1 Return: Mathematische Evidenz Gravitation (GRAV-01 bis GRAV-04)

## Behauptung des Anhangs (Abschnitt 6.1)

Eine Gravitationsrichtung liefert im idealisierten Modell nur zwei unabhaengige Orientierungsinformationen. `OBSERVABILITY_RANK = 2`, `ABSOLUTE_YAW_OBSERVABLE = NO`. Der Berichtsvorschlag (Puffin-World-Gravitation als hochpraeziser Orientierungs-Constraint fuer Roll, Pitch und Yaw) ist damit in dieser Form nicht haltbar.

## Unabhaengige Herleitung

Zustand: kleine SO(3)-Stoerung `delta_theta` (Rotationsvektor). Gravitationsrichtung im Koerperframe `g_b = R^T e_z`, als Einheitsvektor. Linearisierung:

```
delta_g_b = -delta_theta x g_b = [g_b]_x delta_theta
H = [g_b]_x   (3x3 schiefsymmetrisch)
```

Eigenschaften, numerisch geprueft ueber vier Testrichtungen (unter anderem e_z, [0.2, 0.3, 0.9], [1, -2, 0.5], [0.05, -0.01, 0.999]):

1. **Rang:** `det([g_b]_x) = 0` fuer alle g_b (schiefsymmetrisch), alle 2x2-Minoren mit `|g_b| = 1` haben Betrag 1, also Rang genau 2 (GRAV-01, Toleranz 1e-10).
2. **Kernraum:** `[g_b]_x g_b = -g_b x g_b = 0` exakt bis Rundung (Toleranz 1e-12). Der Kern ist die Gravitationsachse; Rotation um sie veraendert die Messung nicht (GRAV-02).
3. **Gegenprobe (GRAV-03):** Rodrigues-Rotation eines Perpendikelvektors um 0,7 rad um die Gravitationsachse laesst die Gravitationskomponente unveraendert (Delta < 1e-12). Yaw ist aus Gravitation allein prinzipiell nicht bestimmbar, nicht nur praktisch schwer.

## Konsequenz fuer NEXUS-VIS

- Ein stabil gerendeter Horizont beweist keine vollstaendig bestimmte raeumliche Orientierung.
- Yaw bleibt in der Klasse UNKNOWN, solange keine unabhaengige Referenz (Magnetometer, visuelle Referenz, externe Bindung) vorliegt (VIS-04).
- Korrespondenz zum Anhang: `GRAVITY_OBSERVATION_DIMENSION = 3`, `OBSERVABILITY_RANK = 2`, `ABSOLUTE_YAW_OBSERVABLE = NO` reproduziert (GRAV-04).

## Abgrenzung

Diese Pruefung ist ein lokales mathematisches Resultat ueber das linearisierte Modell; sie ersetzt keine vollstaendige Beobachtbarkeitsanalyse des gekoppelten INS-Modells (Position und Yaw koennen auch mit Beschleunigung gemeinsam unobserveierbar bleiben; Literatur zur visuell-inertialen Navigation wird im Source-Register gefuehrt).
