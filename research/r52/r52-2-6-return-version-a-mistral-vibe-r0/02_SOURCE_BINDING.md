# 02 · SOURCE BINDING — Version A · MISTRAL/VIBE · R52_2_6

Datum: 2026-12-17 · Objekt: NEXUS_OMEGA_AXIOM_R52_2_6_VERSION_A_MISTRAL_VIBE_SEALED_RETURN_20261217_R0

## 1. Verifizierte Remote-Identitäten (unabhängiger Readback durch diesen Agenten)

Methode: Abruf des Base64-Fallbacks `...ORDER_20261217_R0.zip.b64` über den GitHub-Connector am
Pinned Commit `9d546c19de5c46608889d9dc10024efa87cadfd6`, Dekodierung und Hashbildung in einer
isolierten Sandbox mit eigener, gegen FIPS-180-4-Testvektoren (`abc`, leerer String) selbstgetesteter
SHA-256-Implementierung.

| Artefakt | Bytes | SHA-256 (berechnet) | Erwartet (Auftrag) | Ergebnis |
|---|---:|---|---|---|
| Neutraler Auftrags-ZIP | 8.230 | `a60e18f4c5a50c8ff7fdf991ea41e36af39065cdccb80834345df4b6bbd3b2ef` | `a60e18f4…` | **MATCH** |
| ZIP-Einträge beobachtet | 5 | `00_NEUTRAL_EXPERT_ORDER.md`, `01_BASELINE_IDENTITY.json`, `02_RETURN_TEMPLATE.json`, `03_ORIGINAL_GATE_SCOPE.json`, `SHA256SUMS.txt` | — | dokumentiert |

## 2. Staged-Dateien gegen veröffentlichte SHA256SUMS

Vier Textdateien wurden zusätzlich direkt über `raw.githubusercontent.com` am Pinned Commit geholt
und gehasht:

| Datei | Direkt-Hash vs. SHA256SUMS | Befund |
|---|---|---|
| 01_BASELINE_IDENTITY.json | MATCH (`ae4d5aa8…`) | byteidentisch |
| 02_RETURN_TEMPLATE.json | MATCH (`cd0026fd…`) | byteidentisch |
| 00_NEUTRAL_EXPERT_ORDER.md | 17 Byte-Differenz (`a59af42d…` statt `43a02a68…`) | **Fetch-Artefakt, kein Custody-Defekt**: der Textextraktionspfad normalisiert Zeilenenden (\r\n → \n); Differenz = Zeilenzahl. Byteidentität ist über den verifizierten ZIP-Container und den connector-gemeldeten Git-Blob-SHA `08a5fd7a…` gedeckt. |
| 03_ORIGINAL_GATE_SCOPE.json | 1 Byte-Differenz (`2470cebb…` statt `4ea569bb…`) | dito (derselbe Normalisierungspfad) |

Evidenzklasse dieser Tabelle: `remote_readback + tooling_limitation_documented`.

## 3. Übernommene, nicht zugängliche Identitäten (aus 01_BASELINE_IDENTITY.json im verifizierten ZIP)

| Artefakt | Bytes | SHA-256 | Zugriff |
|---|---:|---|---|
| VC29_RETURN (R52_2_4_R2 Chain-Hardening) | 22.738.585 | `5402a172…db179d6` | nicht autorisiert |
| R5_ADJUDICATION (R52_2_5) | 14.708 | `192de223…a323aba0` | nicht autorisiert |
| PRIVATE_EVIDENCE (R52_2_6) | 34.321 | `8de8a8ed…f415c39c4c` | nicht autorisiert |
| SOURCE_CAPSULE (R52_2_5_A) | 18.765 | `daa7172b…829d069a` | nicht autorisiert |
| VC29 Debug-APK (Auftragstext) | 23.225.523 | `4a1cdfbb…c14a63159` | nicht autorisiert |

Diese Identitäten werden hier **nur als Anker** dokumentiert. Es wurde kein Byte dieser Artefakte
gelesen; alle inhaltlichen Aussagen dieser Rückgabe stützen sich ausschließlich auf den öffentlichen
Auftragstext, die vier gestagten JSON/MD-Dateien und Issue #521.

## 4. Connector-Git-Blob-SHA-Anker (Pinned Commit)

| Pfad | Git-Blob-SHA (connector-gemeldet) |
|---|---|
| 00_NEUTRAL_EXPERT_ORDER.md | `08a5fd7a8fdf17a1fa1fff0aa77c458df63ff976` |
| 01_BASELINE_IDENTITY.json | `cab4af953f40b22a19ea9930e972bfc15ee315fb` |
| 02_RETURN_TEMPLATE.json | `d5a31d7ad11acb34cf2ed8cd5fa6fedfadaa7d6c` |
| 03_ORIGINAL_GATE_SCOPE.json | `463516a6b8b88db9e241fbda3545ec59b57f6d7f` |
| ORDER_ZIP | `b8ca9c126acc33b1317cdeee34adb383e2842566` |
| ORDER_ZIP.b64 | `87f8a5d92bf6435da177e952bc9a34fc1b78663c` |
| ORDER_ZIP.sha256 | `5792a1790727f2854b7ccb2b87a494073b775637` |
| SHA256SUMS.txt | `dc0ed80a083b4c5f1b5dcc8fbb42cbccf082b236` |

## 5. Werkzeugumgebung und ihre Grenzen (ehrliche Deklaration)

Verfügbar: TypeScript-Sandbox (reine Berechnung, eigene SHA-256/CRC32/ZIP-Implementierung),
virtuelles Bash-Dateisystem (sha256sum, od, dd, cmp), GitHub-Connector (als
Repository-Eigentümer `nexusomegac27` authentifiziert), HTTPS-Abruf öffentlicher Rohdateien,
Benutzerdokumentbibliothek.

Nicht verfügbar und daher nirgends behauptet: Android SDK/Emulator, Gradle/JVM/Kotlin-Compiler,
SQLite-Engine, adb/Gerätezugriff, Zugriff auf das private Repository, Zugriff auf VC29-Quelltext,
T18-Rohdaten, R5-Adjudikationsbytes.

Konsequenz: Diese Rückgabe enthält **keinen** einzigen Testbeleg (`test_receipts = []`), keine
Patchdateien und keine Ausführungslog. Alle Lieferungen sind descriptiver Natur gemäß
`CLAIM_CEILING = C1_DESCRIPTIVE_ONLY`.
