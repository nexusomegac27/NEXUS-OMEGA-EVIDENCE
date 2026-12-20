# NEXUS Ω — R16 EXPERT RETURN DELIVERY (RUN_BUNDLE)

Dieser Ordner enthält die vollständige Auslieferung des Experten-Returns
R52_2_15_R16 als RUN_BUNDLE mit nicht-zirkulärem Ω-Siegel.

## Dateien

- NEXUS_OMEGA_R16_EXPERT_RETURN.zip — 86.891 Bytes, 18 Einträge unter dem
  Präfix NEXUS_OMEGA_R16_EXPERT_RETURN/ (16 Manifest-Dateien + 02_IDENTITY
  + SHA256SUMS.txt), Store-Methode, deterministisch (fixe DOS-Zeit
  2026-12-20 00:00, sortierte Einträge).
- NEXUS_OMEGA_R16_EXPERT_RETURN.zip.b64 — Base64-Codierung des ZIP
  (76 Zeichen je Zeile), für textuelle Übertragung.
- NEXUS_OMEGA_R16_EXPERT_RETURN.zip.sha256 — SHA-256-Sidecar.
- NEXUS_OMEGA_R16_EXPERT_RETURN.OMEGA_SEAL.json — detachierte
  Ω-Siegelurkunde (RUN_BUNDLE, Sequenz 13), parent = Identity :R0:4.
  Das Siegel liegt außerhalb des ZIP und prüft den ZIP-Hash — nicht-zirkulär.

## Verifikation (Shell)

    base64 -d NEXUS_OMEGA_R16_EXPERT_RETURN.zip.b64 > NEXUS_OMEGA_R16_EXPERT_RETURN.zip
    sha256sum -c NEXUS_OMEGA_R16_EXPERT_RETURN.zip.sha256
    unzip -l NEXUS_OMEGA_R16_EXPERT_RETURN.zip          # 18 Einträge
    cd NEXUS_OMEGA_R16_EXPERT_RETURN && sha256sum -c SHA256SUMS.txt   # 16/16

Siegelprüfung (jq):

    jq -r '.seal_sha256' NEXUS_OMEGA_R16_EXPERT_RETURN.OMEGA_SEAL.json
    # Erwartet: 1b3b06f6ba5b7dba396b45f79172b0cfcf6bcead6d70add5ff346f82226ece52
    # subject.sha256 == ZIP-SHA-256; parent.sha256 == Identity-Siegel :R0:4

## Finale Hashes (Sequenz :R0:4)

- Manifest SHA256SUMS.txt: 1741 B, SHA-256
  e5f0908c09d9b3358b39c1f6efb4c62a1e655836fe1065ba21104e6a6cec0d66
- Identity-Siegel (02, Sequenz :R0:4): SHA-256
  7b6a3938ba3447a4e2d18b82b2a19a8f161ae459ba31fc42a364a5684f6652a6
- ZIP: 86891 B, SHA-256
  40993a92460a8d3bae44656b4250eb442c660ad42d13f9bbba7e3b2e168f5a77
- RUN_BUNDLE-Siegel: SHA-256
  1b3b06f6ba5b7dba396b45f79172b0cfcf6bcead6d70add5ff346f82226ece52
- Kandidaten-Patch patch.diff: 1297 B, SHA-256
  f32faa82330126c9b7cf23eb5f9801a812528029af69a6cdb080ee41841f2d4b

## Hinweise

- Claim-Ceiling C1_DESCRIPTIVE_ONLY; TERMINALZUSTAND:
  READY_FOR_AXIOM_ADJUDICATION_C1. AI-8 ist nicht selbst-adjudiziert
  (R16-F14/F15) — Adjudikation durch AXIOM.
- Connector-Hinweis: Der GitHub-Dateiabruf stellt jeder Datei eine
  81-Byte-Statuszeile voran (successfully downloaded text file (SHA: ...));
  beim Nachvollziehen der Hashes diese Zeile abschneiden.
- Historie der Regenerationen (:R0:1 bis :R0:4) und Vorfälle R16-E01 bis
  R16-E05: siehe 10_NEXUS_OMEGA_CONTINUITY.json im Stack.
- Ausgeliefert auf isoliertem Branch ohne main-Mutation (Governance-Konflikt
  R16-F11 / OPEN-06 liegt zur Entscheidung bei AXIOM).
