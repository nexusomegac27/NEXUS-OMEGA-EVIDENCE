# R49-02 Return: Ablation und Kandidaten-Ledger (12)

## Repair-Historie (vollstaendig, kein Final-Retuning, Receipt VA05)

Die Pruefung lief in vier dokumentierten Standaenden:

1. Erstlauf (nach Seal-Einbettung): 31 PASS, 7 TYPED_PASS, 16 FAIL. Zusaetzlich 10 Receipts mit verschobenen Feldern (fehlendes Alias-Argument).
2. Nach Padding-Fix (SHA-256, n mod 64 = 55): First-Seal-Check PASS; 15 FAIL verbleibend, darunter der Vorzeichenfehler in MC05 und der Dezimalvergleich in UK04.
3. Nach 15 Einzelkorrekturen (FR05 Knotenraum, DY01 Exponent, DY02 Saturierungsszenario, DY05 Injektionszeitpunkt, DY07 Toleranz auf exakten Eigenwert, DY08 Bias-Burst, MC03 Schwellwert/n, MC05 Vorzeichen, UK04 1.6 exakt + minEig, UK06 robust+adaptiv, CO07 Multiset-Konstruktion, BR01 Vektor, BR02 asymmetrische Exit-Raten, BR03 Schrittzahl, MP02 Revocation-FORBID, CO08 Schrittzahl) und Alias-Fix: 64/64 (55 PASS + 9 TYPED_PASS, 0 FAIL).
4. Zweitlauf und Drittlauuf in frischem Kontext: identischer Run-SHA 3c1f14cca0012f1200d08af46f97d9d67a3f746aa2da557b8169ea4c5005cf57.

Jede Korrektur ist ein Design- oder Implementierungsfehler des Gutachter-Runners, keine Veraenderung der Order-Vorgaben. Die versiegelte First-Judgment-Datei wurde nach der Versiegelung nicht veraendert.

## Kandidaten-Ledger

- B1-Schranke (Cov<=delta^2 I): uebernommen, einseitig typisiert
- B2 geordnete First-Passage: uebernommen, Durchschnittsersetzung abgelehnt
- B3 Dwell-Ungleichung: uebernommen als Instanzkriterium
- B4/B5 Envelope: als typed rule uebernommen, ohne Zahlenanspruch
- Revocation-FORBID im CAS-Mock: uebernommen (Verschaerfung gegenueber R1)
- Huber + adaptive Q Kombination: uebernommen
- Multiset-Neutralitaet des Schedulers: uebernommen (Konstruktion statt statistischer Vergleich)
- Durchschnitts-T-Ersetzung: ABGELEHNT (negativ)
- FRC-841.100 Benchmark: QUARANTINED, keine Uebernahme
- Amplitudenschranke als alleiniges Gefaehrdungskriterium: ABGELEHNT (DY03)
