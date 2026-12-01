# R48-01 GLM R1 Return: ZIP-Manifeste

Die ZIP-Archive werden nach Fertigstellung dieses Stacks gebaut; die finalen Werte stehen in dieser Datei, in `20_FINAL_SEAL.json` und in den `.sha256`-Sidecars.

## 1. Full-Stack-ZIP

- Erwarteter Name: `R48_01_GLM_R1_RETURN_FULL_STACK_20261201_R1.zip`
- Inhalt: saemtliche Stack-Dateien 00 bis 21 plus `99_SHA256SUMS.txt` (alle Mitglieder ohne Verzeichnispraefix, STORED).
- Wrapping: wrapped-76-Base64 (`R48_01_GLM_R1_RETURN_FULL_STACK_20261201_R1.zip.b64`) plus SHA-256-Sidecar.
- Finale ZIP-Werte (Bytes, SHA-256) stehen ausschliesslich im Sidecar und im PR-Body, nicht im Seal (Vermeidung von Zirkularitaet).

## 2. Seal-ZIP

- Erwarteter Name: `R48_01_GLM_R1_RETURN_SEAL_20261201_R1.zip`
- Inhalt: `00_RETURN_HEADER.md`, `02_FRAMEWORK_README.md`, `20_FINAL_SEAL.json` (STORED).
- Wrapping: wrapped-76-Base64 plus SHA-256-Sidecar.

## 3. Verifikationsrezept

```
base64 -d R48_01_GLM_R1_RETURN_FULL_STACK_20261201_R1.zip.b64 > full.zip
sha256sum -c R48_01_GLM_R1_RETURN_FULL_STACK_20261201_R1.zip.sha256
```

Roundtrip-Pruefung (Dekodieren, Entpacken, Bytevergleich je Mitglied) ist Bestandteil des Seal-Baus.
