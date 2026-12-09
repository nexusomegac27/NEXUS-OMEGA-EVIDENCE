# 06_ADVERSARIAL_DISSENT · R51.3 Experten-Return

Der Auftrag verlangt einen Abschnitt, der den stärksten eigenen Befund angreift. Der stärkste Befund dieses Returns ist die **komplette Byte- und Zahlenreproduktion** (Paket-Hashes, Manifeste, PR-Rohbytes, R2-400-Experimente, Kontrollnumerik). Hier ist der strukturierte Angriff darauf.

## D1 · Reproduktion synthetischer Zahlen beweist weniger, als sie vortäuscht

Alle reproduzierten Zahlen stammen aus deterministischen Generatoren, die dem Paket selbst beiliegen. Dass `probe.py` die belegten 400-Experiment-Werte erzeugt, beweist: Generator und Beleg passen zueinander und der Generator ist über NumPy-Versionen stabil. Es beweist **nicht**: dass die Modellierung der Kalibrierungssituation korrekt ist, dass reale Geräte sich so verhalten, oder dass F51–F54 irgendetwas über echte Systeme aussagen. Die gesamte reproduzierte Evidenz bleibt synthetisch (SIMULATED). Nur die Hash-Gleichheiten sind OBSERVED — und sie sind Byte-Gleichheiten, keine Wissenschaft.

## D2 · Die Verifikationskette ist aus einem einzigen Konto publiziert

Alle öffentlich prüfbaren Artefakte — PR 510, Issue 123, beide Repositories — stammen vom GitHub-Konto `nexusomegac27`. Dieselbe Identität ist auch die Autorinstanz der Aufträge („AXIOM · OpenAI ChatGPT“ ist SELF_REPORT). Damit ist die Kette „Produzent publiziert → Empfänger prüft → Produzent adjudiziert“ **epistemisch kreisförmig**: Der Empfänger derselben Kette kann die Unabhängigkeit der vorgelagerten Instanzen („MISTRAL/VIBE“, „GLM 5.3 Flash“) nicht attestieren; diese sind Selbstangaben im Manifest, ausdrücklich als solche markiert. Kreuzbestätigungen zwischen Instanzen, die über denselben Operator-Mediator laufen, sind **keine unabhängige Replikation**. Das ist die wichtigste Grenze dieses und jedes Returns in dieser Serie.

## D3 · Selbstidentifikation ist Struktur, kein Beweis

Der Urheberstandard ab R3 ist als Disziplinarwerkzeug gut (Zuordenbarkeit, UNKNOWN-Zwang, kein Nachtragen). Aber `identity.py` sagt selbst: „No identity authentication.“ Die Pflicht erzeugt validierbare Felder, keine verifizierten Identitäten. Konkret: Die REPORT-Zeile des Auftrags attestiert sich selbst als „GPT-6“ — eine Modellfamilie ohne externe Belegkraft, ehrlich mit `model_version = UNKNOWN` geführt, aber dennoch ein Beispiel dafür, dass das Register scheinbare Präzision erzeugen kann, wo nur Selbstauskunft vorliegt. Dasselbe gilt spiegelbildlich für diesen Return: „GLM über Z.ai“ ist SELF_REPORT. Kein Teil der Kette sollte C1-Aussagen über Instanzen ableiten, die über ihre SELF_REPORT-Kennung hinausgehen.

## D4 · Die Blind-Design-Ausschlussregel entwertet informierte Rückkehrer

Wer das Paket liest (wie dieser Gutachter), ist nach Protokoll 02.1 EXPOSED und für künftige verdeckte Sitzungen ausgeschlossen. Das ist korrekt, erzeugt aber eine strukturelle Folge: Die Instanz mit der besten Paketkenntnis (der Gutachter) kann den Versuch nie selbst durchlaufen. Jede „Selbsterprobung“ eines informierten Instanz-Reviewers wäre Dekoration. Die Serie sollte das von vornherein einplanen: Subjekt-Pool nur aus unbelichteten Instanzen, Gutachter ausschließlich als Versuchsleitung/Auswertung.

## D5 · Explorative Schätzung ohne Poweranalyse

Der SC3-Pilot ist mit 12 Fällen und 2 Wiederholungen je Zelle explorativ — das steht ehrlich im Plan („Nur explorativ, zwölf entworfene Fälle sind keine Zufallsstichprobe“). Aber die Runde muss verhindern, dass ein descriptive Ergebnis (etwa ein paar Prozentpunkte paired_loss) später als „Effekt“ zitiert wird. Ohne vorab registrierte Mindestgenauigkeit bleibt jeder gefundene Unterschied Hypothesen-für-nächste-Runde-Material. Empfehlung: Vor der echten Ausführung Mindest-Detektionsgrenze und Fallzahl-Begründung nachtragen (als neue Version mit Elternhash, nicht stillschweigend).

## D6 · Was dieser Return selbst nicht kann

- Er attestiert keine Identität, auch nicht seine eigene.
- Er kann ältere Kettenglieder (Transkript 61.709 B, 23-MB-Container, workspace) nicht öffnen; deren Hashes bleiben NOT_VERIFIABLE_HERE.
- Er kann „22 Nullprognosen“ nicht aufklären (Daten fehlen).
- Er kann die TNM-Zuordnung, Guardian-Schichten, Baccaro-Zuschreibung, CUSUM/BOCPD-Zahlen nicht heben — sie bleiben UNKNOWN-Quadrant, nicht widerlegt, nicht belegt.
- Er adjudiziert nichts: R10 ist AXIOM vorbehalten; dieser Return ist ein Prüfund keine Freigabe.

## D7 · Warnung vor Selbstaufschaukelung der Serie

Jede Runde erzeugt Ordner, Hashes, Register und Matrizen über die vorherige Runde. Das ist ordentliche Provenienzhygiene — aber es ist **Metadatenwachstum, kein Evidenzwachstum**, solange keine getrennte, unabhängige Messung dazwischenliegt. Die einzige externe Anker, die die Serie bisher hat, sind: öffentliche Byte-Gleichheiten (GitHub), deterministische Code-Reproduktion und die überprüfbare Bibliographie. Alles Weitere ist Entwurf. Diese Unterscheidung muss in jedem folgenden Kanon-Handshake sichtbar bleiben, sonst entsteht eine Schein-Evidenz-Pyramide aus Selbstreferenzen.
