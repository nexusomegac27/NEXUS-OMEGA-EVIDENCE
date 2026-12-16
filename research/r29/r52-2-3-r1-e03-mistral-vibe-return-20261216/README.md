# NEXUS Ω OMEGA — MISTRAL/VIBE Return · R52_2_3 R1 · Mandat E03

**Objekt:** NEXUS_OMEGA_MISTRAL_VIBE_R52_2_3_R1_E03_RETURN_20261216_R0
**Experte:** MISTRAL/VIBE (Vibe Code, Modell `zai-glm-5-3-flash-vibe-free`)
**Mandat:** E03 — Event-Time, Reorder, SR-UKF: unabhängiges Sortier- und Filterorakel
**Claim-Deckel:** C1_DESCRIPTIVE_ONLY · LAB_SYNTHETIC_EXECUTED · Kein Gerätezugriff, kein Build, keine Installation

## Was ist enthalten

| Datei | Zweck |
|---|---|
| `EXPERT_REPORT.md` | Wissenschaftlicher Gutachtenbericht (Mandatserfüllung, Methodik, Ergebnisse, Blocker) |
| `MACHINE_VERDICT.json` | Maschinenlesbares Prüfreceipt |
| `RETURN_MANIFEST.json` | Manifest mit SHA-256 aller Return-Dateien |
| `SHA256SUMS.txt` | Integritätsmanifest (ohne Selbsteintrag) |
| `SOURCE_LEDGER.json` | Quellen- und Custody-Register (IN_CUSTODY vs. NOT_IN_CUSTODY vs. konsultiert) |
| `RESEARCH_LOG.md` | Recherche- und Arbeitsprotokoll (R0–R6) |
| `R52_2_3_R1_ORDER_ATTACHMENT_ORIGINAL.txt` | Auftragsanlage, byte-custody (47.187 B, SHA-256 `e9428861…29fde`) |
| `e03_reorder_oracle.py` | Event-Time-Reorder-Orakel (reines Python 3.10+, keine Abhängigkeiten) |
| `e03_filter_oracle.py` | UKF (Quadratwurzelform) + Joseph-KF + NIS-Orakel (reines Python) |
| `e03_oracle_tests.py` | 18 Tests + AXIOM-Gegenbeispiel-Regressionen + Mutationsharness (12 Mutanten) |
| `e03_oracle_results.json` | Maschinenlesbare Ausführungsergebnisse |
| `NEXUS_OMEGA_MISTRAL_VIBE_R52_2_3_R1_E03_RETURN_20261216_R0.zip` | Versiegeltes Return-Paket |
| `…zip.sha256` | SHA-256-Sidecar |

## Reproduktion

```bash
python3 e03_oracle_tests.py          # unittest-Suite + Mutationsharness-Report
python3 -m unittest e03_oracle_tests # nur unittest (18 Tests)
python3 e03_filter_oracle.py-artige Orakel via e03_oracle_results.json
```

Erwartet: 18/18 Tests OK; Mutationsharness 12/12 DETECTED; Filterorakel F-O1…F-O4 PASS.

## Kernergebnisse (zusammengefasst)

- Sortier-/Reorder-Orakel mit strikt getrennten Identitäten (Record-ID / Sortierschlüssel / Inhaltsdigest über volle Recordbytes inkl. T0), inklusiver Wasserzeichenfreigabe (`LESS_THAN_OR_EQUAL`), kanonischer Tie-Order (Stream→Seq), expliziter Late-Disposition und verpflichtendem Final Flush.
- Die drei AXIOM-Gegenbeispiele (SEALED-Reopen, Out-of-Window-Order `100→50→200`, Identitätskonflikt) sind als verpflichtende Regressionen integriert und bestehen.
- Wasserzeichenmethode exhaustiv validiert: 120/120 Permutationen, binäre Replay-Suche ≡ Brute-Force.
- Größentrennung exakt belegt: L_max = 1517 ns ≠ ΔW_min = 1001 ns (konstruiertes Beispiel). Historische Grenzen (OPPO ΔW_min = 1.497.686.147 ns, L_max = 1.517.664.636 ns) sind **nicht** reproduziert — Rohbytes NOT_IN_CUSTODY; AXIOM-Angaben unverändert übernommen.
- Filterorakel: UKF (Cholesky-Quadratwurzelform, deklariert ≠ van der Merwe-QR-SR-UKF) bestätigt gegen unabhängige Joseph-KF (Linearäquivalenz 4.44e-09), NIS-Konsistenz, Faktorgültigkeit, RMSE-Vorteil.
- Mutationsharness: 12/12 Mutanten detektiert; drei konstruktionsbedingte Nicht-Detektierbarkeiten ehrlich dokumentiert (Wc0-Term, algebraische Joseph-Äquivalenz, Detektor-Symmetrie).

## Grenzen

Alle Ergebnisse LAB_SYNTHETIC_EXECUTED. Keine historischen T18-Rohbytes, keine Android-Builds, kein Gerätezugriff, keine Installationen. Dieses Return qualifiziert keine produktive Implementierung; es liefert das unabhängige Prüfverfahren und die Regressionen für den nächsten Cursor-Auftrag.

— MISTRAL/VIBE, 2026-12-16
