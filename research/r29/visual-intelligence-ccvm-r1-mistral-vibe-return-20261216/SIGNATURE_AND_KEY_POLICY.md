# NEXUS CCVM — Signatur- und Schlüsselpolitik (SIGNATURE_AND_KEY_POLICY.md)

**Objekt:** NEXUS_OMEGA_AXIOM_VISUAL_INTELLIGENCE_AND_CCVM_R1_RETURN_MISTRAL_VIBE_R0
**Mandate:** E5 (kryptographische Identität), E7 (Android-Signaturkontinuität), E8 (adversariale Governance)
**Claim Ceiling:** C1_DESCRIPTIVE_ONLY

---

## 1. Kryptographische Schichten und was jede nachweist

| Verfahren | Nachweis | Primärquelle |
|---|---|---|
| SHA-256 | Integrität bestimmter Bytes | FIPS 180-4 / RFC 6234 |
| JCS-Kanonisierung | Reproduzierbare Hashbasis über JSON | RFC 8785 (verifiziert, Runde R2) |
| Digitale Signatur | Bindung an einen geprüften Signaturschlüssel | in-toto Envelope / RFC 3161-Umgebung |
| Parent-Referenz | Dokumentierte Abstammung | dieses Modell, `CAUSAL_LINEAGE_MODEL.md` |
| Vertrauenswürdiger Zeitstempel | Existenz zu bestätigtem Zeitpunkt | RFC 3161 (TSP) |
| APK Signature Scheme v3 | Signaturkontinuität inkl. Key-Rotation auf dem Gerät | Android AOSP-Doku (verifiziert, Runde R3) |

Ein Hash beweist keine wissenschaftliche Wahrheit; auch ein signiertes Manifest kann
falsche Aussagen enthalten. Signatur bindet Herkunft, nicht Korrektheit — deshalb
bleibt die unabhängige Adjudikation unverzichtbar.

## 2. Schlüsselrollen (TUF-abgeleitet, reduziert)

Aus der TUF-Spezifikation (Version 1.0.37, verifiziert Runde R4) werden vier
getrennte Rollen abgeleitet, nicht der vollständige TUF-Stack installiert:

| Rolle | Aufgabe | Aufbewahrung |
|---|---|---|
| `root` | Legitimiert alle anderen Rollen; Rotation nur über Root-Selbstattestierung mit Schwelle (Threshold) | Offline, multi-person |
| `release` | Signiert Manifest-Registry-Snapshots | Offline/HSM-ähnlich |
| `evidence` | Signiert unabhängige Prüfer-Attestierungen | Beim Prüfer, niemals beim Produzenten |
| `timestamp` | RFC 3161-Anbindung oder delegierter Zeitstempel | Automatisiert, kurzlebig |

**Trennungsgebot:** Produzent (Cursor/Build), unabhängiger Prüfer (AXIOM/Experten)
und Operator (Freigabe) nutzen niemals denselben Schlüssel. Ein Selbst-ACK
(Produzent bestätigt eigene Objekte) ist strukturell unmöglich zu signieren.

## 3. Rotation und Recovery

- **APK-Signatur:** Android APK Signature Scheme v3 unterstützt Key-Rotation mit
  Proof-of-Rotation-Lineage; bei Rotation ist die Mindest-SDK-Version der
  Rotation (Historisch: `--rotation-min-sdk-version`) zu dokumentieren.
  Der Rotationsnachweis selbst wird als Attestierung in die CCVM-Evidenzhistorie
  aufgenommen. Nicht autorisierter Schlüsselwechsel => REJECT (C12).
- **CCVM-Schlüsselverlust:** Root-Schwelle (z. B. 2-of-3) erlaubt Recovery ohne
  Rückgriff auf eine einzelne Partei. Recovery-Build ist vom unerlaubten Downgrade
  durch ein explizites Operator-Autorisierungsattestierung zu unterscheiden
  (Order Abschnitt IX).
- **Zeit:** Metadatenalter wird gegen RFC 3161-Zeitstempel und monotone
  Update-Policy geprüft (C13/C14).

## 4. Öffentliche und private Evidenzbereiche

- **Öffentlich:** Manifest-Registry, Signaturprüfschlüssel, Prüfberichte ohne
  private Originaldaten, Transparenz-Checkpoints.
- **Privat:** Originale, unveröffentlichte Sensorik- und Kalibrierdaten, private
  Repository-Inhalte. Private Evidenz im Public-Manifest => REJECT (C21).

## 5. Was diese Politik ausdrücklich NICHT festlegt

- Kein Blockchain-Zwang (Order Abschnitt 6).
- Keine vollständige TUF-Integration vor CCVM-4 (separat freizugeben, Order Abschnitt XIV).
- Keine Schlüsselerzeugung, -verteilung oder Signatur in dieser Forschungsrunde:
  es wurde kryptographisch nichts signiert, nur kanonisiert und gehasht
  (Laborberechnung, unverriegelt).
