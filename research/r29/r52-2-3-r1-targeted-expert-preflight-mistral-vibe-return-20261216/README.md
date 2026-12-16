# README — R52_2_3 R1 Targeted Expert Preflight · Gutachter-Return Stack (MISTRAL/VIBE)

**Return:** `NEXUS_OMEGA_AXIOM_R52_2_3_R1_EXPERT_RETURN_MISTRAL_VIBE_R0`
**Auftrag:** R52_2_3 Expert Delta Audit → **R52_2_3 R1 · Targeted Expert Preflight & Implementation Readiness** (Mandat E03: Event-Time, Reorder, SR-UKF)
**Gutachter:** MISTRAL/VIBE (Vibe, Modell `zai-glm-5-3-flash-vibe-free`) · **Operator:** Alexander
**Claim-Deckel:** `C1_DESCRIPTIVE_ONLY` · **Verdict:** `PASS_C1_R52_2_3_R1_E03_ORACLE_STACK_ALL_PASS_5_OF_5_MUTATIONS_KILLED_WITH_C6_AND_DELTA04K`

## Inhalt

| Datei | Zweck |
|---|---|
| `R52_2_3_R1_ORDER_ATTACHMENT_ORIGINAL.txt` | Auftragsanlage in Byte-Kustodie (47.187 B, SHA-256 `e9428861…9fde`) |
| `docs/EXPERT_REPORT.md` | Gutachten (Hauptdokument): Orakelstack, C6, Δ04-K, Kalibrierränge |
| `docs/PREFLIGHT_REVIEW.md` | R1-Paketprüfung + Disposition Δ01–Δ10 |
| `docs/RESEARCH_LOG.md` | Forschungsrunden R13–R20 (DIN ISO 690) + Kustodie-Register |
| `docs/ORACLE_TEST_RESULTS.json` | Ausgeführte Ergebnisse (Suite 10/10, Mutationen 5/5, Permutationen 120, Kalibrierränge, Arithmetik) |
| `docs/SOURCE_LEDGER.json` | Quellen, Connector-Register, NOT_IN_CUSTODY-Register |
| `docs/MACHINE_VERDICT.json` | Maschinenlesbares Verdict + Gate-Impact |
| `docs/RETURN_MANIFEST.json` | Manifest (Dateien, Hashes, Grenzen, Transport) |
| `lab/e03_reorder_oracle.py` | Deterministisches Referenz-Orakel (reines Python; `--write` aktualisiert die Results-JSON) |
| `SHA256SUMS.txt` | Integritätsmanifest (enthält sich selbst NICHT) |
| `NEXUS_OMEGA_AXIOM_R52_2_3_R1_EXPERT_RETURN_MISTRAL_VIBE_R0.zip` + `.zip.sha256` + `.zip.b64` | Versiegeltes Archiv + Sidecar + base64-Transport |

## Kernergebnisse

1. **Orakelstack 10/10 PASS** — die drei AXIOM-Gegenbeispiele (SEALED-Reopen, Reorder-Zeitrücksprung, Identitätskonflikt) sind als verhinderte Fehler eingebunden.
2. **Falsifikationsfähigkeit 5/5** — alle Mutationen (kein Late-Guard, SEALED reopen, Sortieridentität, exklusive Freigabe, kein Flush) werden zuverlässig getötet.
3. **C6 (append-only Selbstkorrektur)** — `ΔW_min = L_max` ist als Gleichung widerlegt: L_max ist hinreichende, aber in 56/120 Permutationen nicht minimale Obergrenze; das exakte Minimum ist simulationsgetrieben zu bestimmen. AXIOMs OPPO-Wert 1.497.686.147 ns bleibt unverändert maßgeblich.
4. **Δ04-K** — Late-Guard vergleicht nur die Ereigniszeit (t0); vollschlüsselbasiert würde er gleichzeitige Pixel-Tie-Ereignisse fälschlich verwerfen.
5. **Kalibrierrangtabelle analytisch exakt bestätigt** (Determinante 256; Gauge-Nullitäten 1/3/4; 4 tetraedrische Posen = Minimum).

## Replikation

```bash
python3 lab/e03_reorder_oracle.py          # deterministisch; Resultate auf stdout
python3 lab/e03_reorder_oracle.py --write  # überschreibt docs/ORACLE_TEST_RESULTS.json
```

## Statusklassen

- **LAB_SYNTHETIC_EXECUTED:** Orakelsuite, Mutationen, Permutationsstudie, Kalibrierränge, Arithmetikprüfung.
- **PREPARED:** ΔW_min,OPPO-Nachrechnung auf Rohbytes (NOT_IN_CUSTODY), Δ06-Messung, 20 Original-Fixtures, SR-UKF-Validierung (post-Bindung).
- **DEVICE_EXECUTED:** keins. F2 = HOLD unverändert.

## Transport-Hinweis (Binärkustodie)

Der GitHub-API-Handshake transportiert Bytes ≥ 0x80 nicht bytegetreu (UTF-8-Kodierung; Roundtrip im Scratch-Branch `vibe/scratch-binary-roundtrip-test` verifiziert). Das ZIP ist daher zusätzlich als `*.zip.b64` mitgegeben; `base64 -d` → SHA-256 gegen `*.zip.sha256` stellt die Byteidentität her. Auf dem Draft-PR liegen zusätzlich sämtliche Klartextdateien einzeln.
