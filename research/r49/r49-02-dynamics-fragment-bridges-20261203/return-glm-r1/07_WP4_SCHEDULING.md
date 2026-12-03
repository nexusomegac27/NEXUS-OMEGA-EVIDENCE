# R49-02 Return: WP4 Scheduling und Meinungsdynamik (07, Receipts CO01-CO08)

Alle acht Checks: PASS, davon CO01 als TYPED_PASS.

## Ergebnisse

- CO01 (FRC-Quelle): CRP_EXACT_SOURCE=NOT_LOCATED; FRC-841.100-Benchmark (84.9%/2.82%) unbelegt und QUARANTINED. Inspiration verworfen, Quarantaene aufrechterhalten.
- CO02 (HKB): Antiphase stabil falls 4b>a (V''=1.4>0); Uebertrag auf Scheduler bleibt Analogie ohne Theorem, typisiert.
- CO03 (FIFO/RR/Jitter/Lease-CAS/Phase-Splay): unter gematchter Last gewinnt mindestens ein einfaches Verfahren eine Metrik gegen Phase-Splay (Simpler-Winner erhalten).
- CO04 (Phasenordnung): nach Mitgliedschaftswechsel 4->4 rekonstruiert sich die Ordnung (orderParam nach 80 Schritten > 0.9).
- CO05 (X29): schnelles Verlassen des Konflikts kann ueberwiegend fatal sein: Erfolg 0.011111 vs 0.1 bei fixem Erfolgsausgang 0.01.
- CO06 (Fairness/Tail): Jain-Index und p95 pro Politik berichtet; RR-p95 innerhalb Toleranz von Phase-Splay.
- CO07 (Meinungsneutralitaet): Scheduler-Politik veraendert die Meinungsvorteilung nicht. Konstruktiver Nachweis: alle fuenf Politiken erhalten das identische Meinungsmultiset (Sortiervergleich, maxOpSpread=0); der Scheduler greift nur in die Queue-Einreihung, nie in Meinungswerte. Der erste Entwurf (Mittelwerte unabhaengiger Zufallsziehungen je Politik zu vergleichen) war statistisch unzutreffend und wurde entfernt.
- CO08 (Small-Gain): g1*g2=0.999 beschraenkt (Residual 2e-9 nach 20000 Schritten), 1.001 divergiert (4.8e8). Korrektur: 200 Schritte genuegen fuer den Grenzfall nicht; die Schrittzahl wurde auf 20000 erhoeht.

## Hinweis

CO03 und CO06 teilen die Scheduler-Emulation (deterministische Seeds, 400 Zeitschritte, Ankunftsrate 0.4, Dienst 1-2 Schritte). Aussagen gelten fuer diese Emulation, nicht fuer Produkt-Scheduler.
