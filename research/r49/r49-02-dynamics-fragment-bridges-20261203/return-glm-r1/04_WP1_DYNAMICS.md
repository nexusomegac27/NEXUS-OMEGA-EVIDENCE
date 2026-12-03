# R49-02 Return: WP1 Dynamik (04,Receipts DY01-DY08)

Alle acht Checks der Dynamik-Familie: PASS.receipts 0009 bis 0016.

## Ergebnisse

- DY01 (ISS-Bound): x[k+1]=0.8x[k]+0.1, 1000 Schritte. Schranke delta(1-a^(k+1))/(1-a) in jedem Schritt eingehalten, viol=0, Konvergenz gegen 0.5. Korrektur gegenueber einem Entwurf: der Exponent muss k+1 sein, weil die Update-Formel den Zustand nach dem (k+1)-ten Schritt bewertet.
- DY02 (Saturierung, X23): Referenzsprung auf 1.3 mit clip(+-1). Angewandte Stellgroesse nie ueber Limit (actuationViolations=0), Saturierung aktiv genutzt (saturationSteps>0), gemessener maxState bleibt unter 1.5. X23-Logik: unbegrenzte Korrektur -100 auf Input 100 zugelassen, Referenz nie als gebrochen markiert.
- DY03 (Amplitude vs Energie): identische Amplitude, Energie konstant 500 vs Impuls 1. Amplitudenschranke allein unzureichend.
- DY04 (Chaos vs Rauschen): Lyapunov logistisch (r=3.9) > 0.2, lineares Rauschen < 0, reine Stoerung max 0.15. Keine Falschlabelung.
- DY05 (Referenzfehler injiziert): Sprung 1.0 auf 1.5 bei t=50, Abweichung beim Injektionszeitpunkt 0.5 gemessen (vor der Reglerwirkung), Erholung nach 6 Schritten.
- DY06 (legitime Aenderung vs Recovery): Adaptation folgt neuem Soll 1.5, restore-old-Referenz scheitert.
- DY07 (X25 + Dwell): rho(BA)=1.4571067812 (exakt 1.4571067811865476), Paar divergiert (maxNorm>100), blockweise Dwell tau=3 stabilisiert diese Instanz (Decay 0.09504316). Instanzaussage, kein universeller Dwell-Satz.
- DY08 (Mehrfachstoerung + Zensierung): Burst (persistenter Bias 0.5) plus Drift, 40 Laeufe, Nenner 40 vollstaendig gemeldet; nicht erholtete Laeufe zensiert gezaehlt.

## Methodische Hinweise

DY02 und DY05 wurden gegenueber dem ersten Entwurf praezisiert: Saturierung muss durch einen Referenzbereich jenseits der Stellbegrenzung tatsaechlich aktiviert werden; die Injektionsabweichung ist vor der ersten Reglerwirkung zu messen, sonst verschluckt der Regler den Sprung. DY08 nutzt einen persistenter Bias-Burst statt einer oszillierenden Stoerung, damit Nichterholung ueberhaupt auftreten und Zensierung berichtet werden kann.
