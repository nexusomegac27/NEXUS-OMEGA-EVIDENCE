# NEXUS CCVM — Update-Threat-Model (UPDATE_THREAT_MODEL.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Mandate:** E8 (adversariale Governance), gestützt auf E5/E7
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY — dies ist ein Prüfdesign, kein nachgewiesener Schutz.

---

## 1. Bedrohungsbild (TUF-abgeleitet, verifiziert Runde R4)

| # | Risiko | Angreifermodell | Gegenmaßnahme | Negativkontrolle |
|---|---|---|---|---|
| T1 | Manipulierte APK (Byte-Flip) | MitM / kompromittierter Produzent | Hash- und Signaturprüfung gegen Manifest | C01 |
| T2 | Manifest-Manipulation | MitM / kompromittierter Produzent | Manifest-ID = SHA256(JCS(Kern)); ID außerhalb des Kerns | C02 |
| T3 | Falscher Vorgänger | Produzent | Parent-Bindung mit Rehash | C07 |
| T4 | Vertauschtes Manifest | Distribution | Prüfung der zugehörigen Artefaktidentität | T1/T2-Kombination |
| T5 | Veraltete Update-Information (Freeze) | Replay-Angreifer | Metadatenalter + vertrauenswürdige Zeit | C13/C14 |
| T6 | Nicht autorisierter Downgrade | Insider / Replay | Monotone versionCode-Policy; Downgrade nur mit explizitem Recovery-Attestierung | C13 |
| T7 | Verlust/Kompromittierung Signaturschlüssel | Schlüsseldiebstahl | Root-Schwelle, dokumentierte Rotation (APK v3 Proof-of-Rotation) | C12 |
| T8 | Gefälschter Prüferstatus | Social Engineering / Insider | Signierte unabhängige Attestierung, Rollentrennung | C23 |
| T9 | Nachträglich entfernte Negativbefunde | Insider | Append-only Evidenzhistorie | C15 |
| T10 | Divergierende Historien | Fork-Konflikt | Unabhängige Checkpoints, Konflikterkennung | C15, C22 |
| T11 | Wiederverwendete Freigabe | Insider | Freigabe bindet an exakte Artifact-Identität | C11 |
| T12 | Doppelte/ambige Identitäten | Fehler oder Angriff | Vollhash-Eindeutigkeit; Kurz-ID-Kollision => AMBIGUOUS | C22 |
| T13 | Synthetischer Test als Gerätevalidierung | Produzent | Testklassen-Trennung (synthetisch ≠ physisch) | C18 |
| T14 | Unautorisierte Kalibrierübernahme | Insider | Kalibrierübernahme nur mit Operator-Attestierung | C19 |
| T15 | Private Evidenz-Leakage im Public-Manifest | Fahrlässigkeit | Public/Private-Bereichstrennung | C21 |
| T16 | Versionsanzeige suggeriert Installation | UI-Produzent | Anzeige nur mit Device-Installation-Receipt | C24 |

## 2. Struktur der Abwehr

Verteidigung ist **schichtenweise und unabhängig**: Byte-Integrität (SHA-256),
Herkunft (Parent-Bindung + Build-Provenance nach SLSA/in-toto), Zeit (RFC 3161,
monotone Policy), Autorität (getrennte Schlüsselrollen, Threshold) und
Wissenschaft (append-only Evidenzhistorie). Keine einzelne Schicht ist
vertrauenswürdig allein; jede Negativkontrolle prüft genau eine Schicht
gegen einen genau benannten Defekt.

## 3. Ausdrücklich NICHT durch dieses Modell abgedeckt

- Laufzeitsicherheit der App selbst (R53_OPERATIONAL = NOT_AUTHORIZED).
- Schutz vor vollständig kompromittiertem Operator mit gültigen Schlüsseln —
  hier hilft nur Prozess (Vier-Augen, Adjudikation), keine Kryptographie.
- Quantensichere Verfahren — außerhalb des Scopes dieser Runde.
- Es wurden keine Angriffe ausgeführt; alle 24 Prüfdesigns sind PREPARED_NOT_EXECUTED.
