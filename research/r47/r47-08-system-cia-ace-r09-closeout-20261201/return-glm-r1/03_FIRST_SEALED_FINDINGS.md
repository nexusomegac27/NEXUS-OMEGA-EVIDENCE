# 03_FIRST_SEALED_FINDINGS — R47-08 (GLM-R1-Lane) — 2026-12-01

**Ehrliche Reihenfolge:** Die frozen expectations wurden VOR dem Accepted Run versiegelt (02_PREREGISTRATION.md). Zwei kalibrierende Pilotläufe (35/40, dann 39/40) fanden vor dem Seal statt und sind mit allen Details im D-Ledger (02 §9, 15) offen gelegt; der Accepted Run (40/40) läuft gegen die unverändert übernommenen frozen expectations (einzige nachträglich dokumentierte Anpassung: Stressdauer 20000→5000 Schritte aus Sandbox-Speichergründen, Toleranz unverändert).

## Versiegelte Erstbefunde (Hypothesen vor dem Lauf)

1. **SYS08:** Die vollständige Vertrauenspipeline ist in-process mit tatsächlichen Zustandseffekten (transaktionaler Journal-Store) nachweisbar; echte HTTP-/SQLite-Ausführung bleibt NOT_RUN.
2. **FUS08:** Die R47-7-Reparatur (Sigma-Punkte aus Spalten von S, positive Diagonale via Spaltennegation, kein Doppelzentrum) hält gegen unabhängige analytische KF-Orakel mit neuen Seeds bis ~1e-15; die Joseph-Äquivalenz gilt nur bei optimalem Gain; echte SR-Operationen (QR, Update/Downdate) mit getypten Fail-Closed-Grenzen.
3. **CIA08:** Im synthetischen Modell erzeugt evidenzgebundener Austausch (C3) mehr nützliche Revision als schädliche Konformität, während frühe Debatte (C1) messbare schädliche Konformität erzeugt; alle Zählungen mit exakten Denominatoren; KEINE Aussage über echte LLM-Agenten.
4. **ACE08:** Quellen-, Kontext- und Schlussfolgerungsidentität sind separat prüfbar; die „korrekte Zahl aus dem falschen Experiment"-Falle wird getypt abgelehnt.
5. **SO08:** Retention im T2-Fixturraum bei vollständiger Negative-Transfer-Schärfe im T3-Raum; die Fixtur zeigt Mechanik, keinen LLM-Vorteil.
6. **SYM08:** Kein Fundament maskiert einen Defekt eines anderen; Signatur ≠ Wissenschaft; Wissenschaft ≠ Autorisierung.
7. **BT08:** Die Ableitungskette endet bewusst bei der Gerätepose; BodyTwin-Validierung bleibt PLANNED_NOT_BOUND.

## Nach dem Accepted Run bestätigte Kernkennzahlen

- FUS08-01 maxDev **5,6e-16** (80 Schritte, Seed 480201); FUS08-02 Φ-Semigroup 0, Qd-Semigroup 1,7e-18, variabel-dt **2,2e-16**; FUS08-05 Stress (5000 Schritte) **3,4e-14**.
- FUS08-03: fake-Joseph optimal 1,1e-16, Suboptimalkluft 3,4e-2, Vektor-Joseph 2,6e-16.
- FUS08-06: Drift erkannt (0,424 > 0,15), naive Fusion 0,5 vs. wahr 0,9 (überkonfident), NEES 2,019, NIS 0,992, |ρ₁| 0,042.
- CIA08-06: C0 0,639 / C1 0,682 / C2 0,690 / C3 0,839 / C4 0,840 (Endakkuraten, synthetisch); C1 schädliche Konformität 55 Fälle; C3 nützliche Revision 420 vs. schädlich 74; Baseline-Instabilität 0,046 vs. Revisionsrate 0,286.
- SYS08: alle 12 PASS inkl. Crash-/Rollback-/Lost-ACK-Klassen.

Alle 40 Witnesses PASS; Determinismus-Gegenprobe identisch.
