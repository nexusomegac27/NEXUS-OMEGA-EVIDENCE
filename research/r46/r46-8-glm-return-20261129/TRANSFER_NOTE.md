# TRANSFER_NOTE — R46-8 GLM Return ZIP-Übertragung (Base64-Brücke)

Objekt: `NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip`
Zweck: Die GitHub-Inhalte-API trägt ausschließlich UTF-8-Nutzlasten; das binäre ZIP wird daher byteexakt als `NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip.b64` übertragen (Zeilenlänge 76, Standard-Base64, keine Prüfsummenzeilen).

## Herkunft (Kustodie des Versenders, lokal verifiziert)

- ZIP: 68.596 Bytes
- ZIP SHA-256: `7deec483857f18136a5834db5332e1f25d9c6e9dcca1aeb430490e182be0e1c2`
- Sidecar `NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip.sha256`: MATCH
- `unzip -t`: PASS (29 Mitglieder), CRC-Neuzuordnung 29/29 PASS
- Manifest-Loose-Rehash: 28/28 (MANIFEST.txt selbst ausgenommen, eingebettet)
- Base64-Roundtrip vor Push: `base64 -d ZIP_DELIVERY.b64 | sha256sum` → identisch mit ZIP-SHA-256

## Rekonstruktion (Empfänger)

```
base64 -d NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip.b64 \
  > NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip
sha256sum -c NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip.sha256
unzip -t NEXUS_OMEGA_R46_8_GLM_RETURN_FULL_STACK_20261129_R0.zip
```

Erwartung: SHA-256 `7deec483857f18136a5834db5332e1f25d9c6e9dcca1aeb430490e182be0e1c2`, 29 Mitglieder, CRC fehlerfrei, Manifest eingebettet (MANIFEST.txt im ZIP-Wurzelverzeichnis).

## Inhalt des ZIPs (29 Mitglieder)

12 Textberichte (00_SEALED_FIRST_FINDINGS … 11_RESOURCE_BALANCE), 10 Ergebnis-JSONs (results/), 6 ausführbare Skripte (scripts/), MANIFEST.txt (eingebettet). Gliederung und Zustandsmaschine siehe MANIFEST.txt und 02_RETURN_TOTAL.md.

Kein Merge, keine Produktivoperation, CLAIM_CEILING = C1_DESCRIPTIVE_ONLY.

NEXUS OMEGA
