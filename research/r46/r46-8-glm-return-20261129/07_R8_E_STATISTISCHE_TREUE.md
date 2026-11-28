# 07 · R8-E — Statistische Evidenztreue und korrelierte Unsicherheiten

Status: PASS_CANDIDATE (C1) · Ausgeführt: ja, vorab registriertes Design · Skript: `scripts/r8e_hac_mc.py` · Ergebnisse: `results/R8E_results.json`

## 1. Vorabregistrierung (vor der Ausführung fixiert)

Um die adjudizierten Prereg-Misses („T200 .3835 vs ≤.15; T1000 .2935 vs ≤.10; post-hoc Bandbreite") nicht zu wiederholen, wurde das Design **vor** der Ausführung fixiert: AR(1)-Reihen, ρ ∈ {0.0, 0.5, 0.9}, N=200, Bandbreite m ∈ {NW-Regel ⌊4(N/100)^{2/9}⌋, 4, 10, 30}; zusätzlich ρ=0.9, N=1000, m=Regel; 4000 Wiederholungen je Szenario, feste Seeds (46800+i); nominell 5 %, zweiseitig z=1.96; **keine** nachträgliche Bandbreitensuche, Ergebnis wird unverzerrt berichtet.

## 2. Eigene Monte-Carlo-Ergebnisse (Newey-West-Bartlett, Mittelwerttest)

| Szenario | Empirischer Fehler 1. Art (nominal 5 %) |
|---|---|
| ρ=0.0, N=200, m=4 | 5.92 % (Korrekt-Sanity) |
| ρ=0.5, N=200, m=4 | 9.60 % |
| **ρ=0.9, N=200, m=Regel(=4)** | **37.30 %** |
| ρ=0.9, N=200, m=10 | 25.32 % |
| ρ=0.9, N=200, m=30 | 19.00 % |
| ρ=0.9, N=1000, m=Regel(=6) | 28.93 % |

Implementierungskreuzprüfung: meine t-Statistik gegen `statsmodels` HAC (Newey-West, use_correction=False) auf derselben seriellen Stichprobe: relative Differenz **4.7×10⁻¹⁶** (numerisch identisch). Die Szenariengröße ist damit eine **eigene Produzentenzahl dieser Sandbox**, nicht eine Übernahme fremder Berichte.

## 3. Befund und Einordnung

(1) Die übliche automatische NW-Regelbandbreite (hier m=4) garantiert bei starker Autokorrelation (ρ=0.9, N=200) keine nominelle Fehlerrate — meine Ausführung ergibt 37.3 % statt 5 %. (2) Größere feste Bandbreiten reduzieren den Fehler (25.3 % bei m=10; 19.0 % bei m=30), erreichen aber nominal nicht — das rechtfertigt **weder** eine pauschale HAC-Verwerfung **noch** eine automatische Übernahme einer nachträglich optimierten Bandbreite; Bandbreitenwahl bleibt modellgebunden und vorab zu registrieren. (3) Die Größenordnung meiner Zahlen deckt sich mit den adjudizierten Produzentenberichten (0.3745/0.3835/0.3600 bei T200; 0.2935 bei T1000) — Unabhängigkeit meiner Ausführung: eigene Implementierung, eigene Seeds, eigene Umgebung.

## 4. Live-Literaturverbindung (R8-H-Querschnitt)

Die von mir gefundene HAC-DANIS-Originalarbeit (arXiv 2611.03477v1, Details in R8-H) benennt in ihren Future-Work-Punkten selbst „a data-driven bandwidth in place of the fixed rule" und „an empirical study of the size and the power of the test with repeated runs" — d. h. die Originalautoren bestätigen exakt die Grenze, die meine Monte-Carlo quantifiziert. Zusätzliche Bandbreitenquellen: Müller (2014, „HAC Corrections for Strongly Autocorrelated Time Series"), arXiv 2509.23256 (Prewhitening/Eigen-Adjustment-Defekte), arXiv 2603.03997 (Bandbreitenwahl für räumliche HAC).

## 5. NIS/NEES-Disziplin

Für historische Aggregate ohne Innovations-/Kovarianz-/Referenznachweis werden keine NIS/NEES-Werte erfunden; der R8-B-Validator lehnt NIS ohne Innovationsvoraussetzung typisiert ab (DENIED_NIS_WITHOUT_PREREQ). Cross-Runtime-Zahlenparität (R8-F) ist keine physische oder statistische Validierung und wird als solche geführt.
