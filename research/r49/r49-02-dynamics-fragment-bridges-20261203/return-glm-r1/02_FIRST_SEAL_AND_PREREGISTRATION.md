# R49-02 Return: First Seal und Preregistrierung (02)

## Seal

- Datei: first_judgment.json, 7.223 Bytes, 43 Zeilen
- Massgeblicher Seal (SHA-256 der Dateibytes, nach Padding-Fix): c05760fed09e4ca2e5519f7be9b986354de4311b2e23811579525e85d1ef5339
- Urspruenglich notierter Wert: 28efda638705fbfede49344878da600feead8c08c86b41e113d23fa9c11c9deb (nur mit defektem Padder reproduzierbar; siehe Seal-Integritaetsereignis in 00)
- Zeitpunkt der Versiegelung: vor der ersten NEW-Ausfuehrung, 2026-12-03
- Der vollstaendige Text ist als Konstante FIRST_JUDGMENT_TEXT im Runner eingebettet; der Check FR07 (R49-02-T-0007) verifiziert die Hash-Gleichheit von eingebetteter Konstante und erwartetem Seal zur Laufzeit: PASS

## Inhalt des Seals

- Expositionserklaerung (Produzent=Gutachter, rekonstruierte Modelle, kein Geraetezugriff)
- Expositionspositionen F1 bis F8
- Acht unabhängige Vorhersagen vor den Messungen:
  - P-FR: Fragmentregister und Graph bleiben konsistent; leere Kanten sind kein Unabhaengigkeitsbeweis
  - P-DY: Saturierung bindet den Zustand; rho(BA)=1.4571067812>1 (X25), Dwell tau=3 stabilisiert diese Instanz
  - P-MC: Differenzidentitaet h'-h=N'[(T'-T)h+(r_s'-r_s)] gilt exakt; Ordnungswechsel veraendert F_H (X28: 0.18 vs 0.118)
  - P-UK: Varianz 0 vs 1 bei identischer Amplitude (X26); Erwartungswerte 1.25 vs 50 (X27)
  - P-CO: Erfolg 0.011111 vs 0.1 (X29); einfachere Scheduler gewinnen mindestens eine Metrik
  - P-BR: B1 meldet nur obere Schranke; B3-Faktor 0.729 begrenzt, 1.141 divergiert
  - P-MP: schwacher Guard EFFECT bei falschem Akteur, echter CAS-Mock lehnt ab (X22)
  - P-VA: FA=0, FR=0 auf eigener 28-Fall-Batterie; Wilson-CI 13 vs 273 deutlich unterschiedlich
- Drei Dissenspositionen gegenueber dem Order-Text, u.a. zur Bewertung von Dwell-Aussagen als Instanzaussage statt Universalsatz

## Preregistrierte Auswertung

Der Runner bildet den Run-SHA als SHA-256 ueber die kanonische Serialisierung von {object, orderSha, firstJudgmentSha, receipts}. Der Final Seal (Datei 15) wird ausserhalb des Runners gesetzt und membered die uebrigen Dateien (Receipt VA08).
