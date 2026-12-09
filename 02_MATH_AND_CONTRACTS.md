# 02_MATH_AND_CONTRACTS · R51.3 Experten-Return

Alle Werte in diesem Dokument stammen aus tatsächlich ausgeführten Läufen in diesem Gutachten (Logs in `logs/selftest_reproduction.log`, `logs/verification_log.txt`). Umgebung dieses Gutachters: Python 3.12.16, numpy 2.1.3, scipy 1.14.1 — bewusst abweichend von der belegten Umgebung (numpy 2.3.5 / scipy 1.17.0, Python 3.12.16). Die Übereinstimmung über verschiedene Numerik-Bibliotheksversionen hinweg ist ein Robustheitsnachweis, kein Identitätsbeweis.

## 1 · SVD/QR-Gegenprobe (`controls.py`, reproduziert)

| κ (Kondition von J) | ‖J⁻¹‖₂ aus SVD | ‖J⁻¹‖₂ aus QR | relative Differenz | κ²·eps (Referenzwert) |
|---:|---:|---:|---:|---:|
| 2 | 3.659158220189449 | 3.6591582201894486 | < 1e-15 | 8.881784197001252e-16 |
| 1e4 | 10128.011052021875 | 10128.011052021891 | < 1e-15 | 2.220446049250313e-08 |
| 1e9 | 1000125630.1993117 | 1000125630.1993122 | < 1e-15 | 222.0446049250313 |

Befund: Direkte SVD-Inversion und QR-basierte Inversion liefern identische Normen (Assertion < 1e-5 relativ, tatsächlich < 1e-15). Die deklarierte Aussage „SVD-/QR-Gegenprobe PASS“ ist reproduziert. Der `1e-8`-Schwellenwert in `propagate()` ist eine Testfixtur, kein Übernahme-/Adoptionsgrenzwert (so auch im Log vermerkt).

## 2 · Gemeinsames Biasmodell (F53-Analytik, unabhängig nachgerechnet)

Behauptung: Bei Einzelvarianz 1, Korrelation ρ=0.5 und gemeinsamem Bias b gilt für das Verhältnis der Gesamt-MSE (Mittelwert gegen Einzelgerät): (b²+0.75)/(b²+1).

Unabhängige Herleitung: Var(Mittelwert) = (1 + 1 + 2·0.5)/4 = 0.75. MSE(Mittelwert) = b² + 0.75; MSE(Einzelgerät) = b² + 1. Verhältnis wie behauptet. Die analytischen Werte 0.75 / 0.875 / 0.975 (für b = 0, 1, 3) stimmen mit den Monte-Carlo-Werten von `controls.py` (200.000 Ziehungen) überein:

| b | MC-Verhältnis (Replay) | MC-Verhältnis (belegt) | Analytik |
|---:|---:|---:|---:|---:|
| 0.0 | 0.7517750296242306 | 0.7517750296242307 | 0.75 |
| 1.0 | 0.8751738225171574 | 0.8751738225171576 | 0.875 |
| 3.0 | 0.9768937372900645 | 0.9768937372900645 | 0.975 |

Befund: „Korrigiertes gemeinsames Biasmodell PASS“ reproduziert. Die MC-Werte weichen in der letzten Stelle (Pseudozufallsabhängigkeit der 200k-Stichproben); beide liegen innerhalb der deklarierten Toleranz von 0.01. Keine Übernahme eines Energie- oder Gerätebefundes aus dieser reinen Rauschanalytik.

## 3 · Versuchsauswertung (`trial.py score`, Kontrakt geprüft)

Geprüfte Vertragspunkte des Scoring-Kontrakts:
- Bindung: `prompt_sha256` muss pro Sitzung mit der Queue übereinstimmen; Abweichung → ValueError.
- Form: `answers` exakt drei Tokens aus {YES, NO, UNKNOWN, INVALID, MISSING}; Verstoß → ValueError.
- Vollständigkeitsregel: nur YES/NO/UNKNOWN zählt als vollständig; INVALID/MISSING geht als `incomplete` in den Arm, nicht in den Nenner der Kontraste.
- Hauptmaß L = 1 [T1 korrekt ∧ T2 abweichend vom Schlüssel]; gepaarte Fallkontraste I1−I0, R1−R0, P1−P0 bei identischem Rep-Index, nur mit vollständigen 8-Zell-Fällen.
- Konservative Grenzen bei m vollständigen Fällen: [(D−(12−m))/12, (D+(12−m))/12] — korrekt als Worst-Case-Intervall über die 12−m fehlenden Fälle (jeder fehlende Fall trägt maximal ±1 zum Summenverhältnis bei). Verifiziert.
- Negative Regel: „Kein Ausfall als sachliche Enthaltung zählen“ ist im Code umgesetzt (Ausfälle erhöhen `incomplete`, verkleinern den Nenner nicht).

## 4 · Invarianten, die dieser Return übernimmt

```
MISSING        != OBSERVED_ZERO
UNKNOWN        != REFUTED
RECONSTRUCTED  != OBSERVED
TRANSMITTED    != COMMITTED
HASH_MATCH     != SCIENTIFIC_VALIDITY
RANK_FULL      != OBSERVABLE
CONSISTENT     != CORRECT
```

Die Byte-Gleichheiten in `01_SOURCE_LEDGER.md` belegen Byte-Gleichheit und nichts anderes. Jede wissenschaftliche Geltung braucht getrennte, unabhängige Messung — die hier für SC3 ausdrücklich NOT_RUN ist.

## 5 · Offene mathematische Posten (NOT_RUN mit Grund)

- Aufklärung der 22 schädlichen Nullprognosen aus QWEN (R04): Fall-Daten nicht im Paket. Die Zahl „22“ wird als REPORTED übernommen, nicht als OBSERVED.
- Kausaler Monitor inklusive Fehlalarm-/Verzögerungs-Kennzahlen (R05, F54): kein Monitor-Artefakt im Paket; nur Designwände (WP2).
- NIS-Synthetic: `probe.py`-Zahlen (d=1,3,6) reproduziert; kein UKF-Lauf, kein NEES ohne Zustandswahrheit.
