# R48-6 Actual Visual Outputs (Lane GLM R1)

Status: SYNTHESE_DATEN_ONLY. Es gibt keinen physischen Bildschirm-, Raster- oder Sensoroutput in dieser Runde (NEW_PHYSICAL_CAPTURE=NO, physischer Root NOT_ACCESSED). Alle "visuellen" Groessen sind deterministisch berechnete Zahlenreihen aus dem Runner.

## Tatsaechlich erzeugte Outputs (berechnet, nicht deklariert)

1. Spektrum-Gate (FU-11): Peak-SNR 14.2 gegen Gate 10.0 -> PASS; max|Rahmen| der 100 Rahmen-Frames liegt unter dem Gate -> PASS. Beides sind berechnete Zahlen, keine Screenshots.
2. Conformal-Abstentionsflaeche (FU-10): Coverage 90.6%, mittlere Setbreite 4.512; die "Abstentionszone" ist als Intervallbreite quantifiziert, nicht als Bild.
3. Fusion-Ablation (FU-12): Balkenwerte Full/-Ablationen/-Paar (siehe 05), gepaart ueber identische Zufallsbasis.
4. Kalibrierungs-Reliability (AD-04): 10 Bins, ECE 0.0328, Brier 0.2063, 8/10 Bins im 2sigma-Band.
5. X12-Gate-Tabelle (MB-04): FA/FR-Matrix allow/deny/structural exakt 4/0, 0/4, 0/0.

## Was NICHT erzeugt wurde (ehrliche Abgrenzung)

- Kein Rasterbild, kein Display-Capture, kein Foto, kein Chart-Export aus einer echten Laufzeitumgebung.
- Kein Vorbild-Output einer anderen Lane wurde reproduziert oder nachgestellt.
- Alle Visualisierungen im Canvas-Report sind Darstellungen der hier berechneten Zahlen; sie sind keine zusätzlichen Evidenzquellen.

Status der Kategorie: NOT_RUN_RESOURCE fuer echte visuelle Captures; Proxy-Outputs als DETERMINISTIC_PROXY_NOT_REAL_RASTER gelabelt.
