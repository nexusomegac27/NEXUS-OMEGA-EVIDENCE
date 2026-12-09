# 07_R51_MINIMAL_DELTA · R51.3 Experten-Return

## Was dieser Return gegenüber dem R51.3-Stand neu beigetragen hat

1. **Cross-Version-Reproduktion der R2-400-Experimente** (F51): erstmals unter numpy 2.1.3 / scipy 1.14.1 gegen die belegte Umgebung 2.3.5 / 1.17.0 — alle Mediane identisch, alle Zählwerte identisch. Neue Erkenntnis: Die Ergebnisse sind nicht versionsgebunden.
2. **Doppel-Lauf-Determinismusnachweis** für `trial.py plan 513`: bitidentische `key.jsonl`/`queue.jsonl` über zwei unabhängige Ausführungen (Hashes in 03 §1) — Registrierungsbasis für künftige echte Sitzungen.
3. **Byte-exakter öffentlicher Nachweis der Transferkette**: PR-510-Rohdateien (15.517 B, `96ec7b00…`; 890 B, `8627da52…`) am Head `347b3124…` direkt vom öffentlichen Repository gehasht — erstmals ohne Umweg über Operator-Kopien.
4. **K7-Primärnachweis verdoppelt**: Crossref (DOI registriert) und PubMed E-utilities (PMID 42826112 mit Titel/Journal/Datum/Autoren) unabhängig voneinander bestätigt.
5. **EXPOSED-Doktrin operationalisiert** (03 §3): Ein informierter Gutachter ist per Protokoll für verdeckte Sitzungen dauerhaft ausgeschlossen; der Return kodifiziert den zulässigen Weg (unbelichtete Subjekte + getrennte Versuchsleitung).
6. **Identity-validiertes Eigenregister**: `authors.jsonl` dieses Returns besteht den eigenen `identity.py`-Validator; alle UNKNOWN-Felder ehrlich geführt.
7. **Falsifikationsmatrix P1–P20** mit Widerlegungsbedingungen je Position — erstmals ist für jeden Posten angegeben, was ihn fallen würde.

## Was bewusst nicht geschah (mit Grund)

- Keine simulierten Prüfrunden (Verbot im Auftrag), kein Self-ACK, kein Merge, keine Gewichtsänderung, keine Geräteaktion, keine Sandbox-Installation.
- Keine Ausführung des SC3-Sitzungstests (EXPOSED-Ausschluss).
- Keine Adjudikation von F51–F54 (R10-Zuständigkeit), keine Änderung von Ω oder k*.

## Empfohlener kleinster nächster evidenzproduzierender Schritt

**Rang 1 (geringste Kosten, größter Erkenntnisgewinn):** Operator vermittelt die 192 SC3-Sitzungen mit **unbelichteten Instanzen** über getrennte Versuchsleitung (eine Instanz je Arm, frische Kontexte, Queue-Hashes vorab eingefroren). Kosten: reine Mediation, keine Infrastruktur. Ertrag: erster echter OBSERVED-Datensatz der Serie; jede andere Position bleibt davon unberührt.

**Rang 2:** Falldaten der 22 QWEN-Nullprognosen in die Verwahrung legen (Bytes + Hash), damit R04 die Ursachenfrage je Fall entscheiden kann. Kosten: minimale Übertragung. Ertrag: ein REPORTED-Wert wird prüfbar.

**Rang 3:** Ein getrennt attestierter Kanal für Instanz-Identitäten (EXTERNAL_ATTESTATION mit `proof_sha256` je Instanz), um P19/P20 aus der Matrix zu heben. Kosten: moderat. Ertrag: die Kreisform-Problematik (Dissens D2) wird erstmals angreifbar.

## Dispositionen F51–F54 (Empfehlungen mit Widerlegungsevidenz)

| Kandidat | Empfehlung | Widerlegung wäre |
|---|---|---|
| F51 | halten als Kandidat; Beleg nur synthetisch (P15) | reale Kalibrierung mit vollem Rang bei degenerierter Anregung, die korrekt ist |
| F52 | halten; Zeit-/Rotationsanteil synthetisch (P16) | reale Starrkörper-Messung, die gemeinsame Extrinsik trotz fehlender Starrheit validiert |
| F53 | halten; Formel analytisch+MC gesichert (P17) | Gerätefusion, deren MSE-Verhältnis die Formel außerhalb der Unsicherheit verletzt |
| F54 | halten; Persistenzprobe synthetisch (P18) | ein reproduzierbarer Lauf, bei dem Reihenfolge-/Byteunterschiede keine Digest-Differenz zeigen |
