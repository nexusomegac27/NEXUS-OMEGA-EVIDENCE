# R47-06 GLM-R1 · 11_SOURCE_REGISTER — 2026-12-01

Alle Quellen read-only; keine Installation, keine Adoption fremden Codes. Abrufdatum dieses Rounds: 2026-11-30 (Deep-Research-Fenster), Registereintrag 2026-12-01.

## Order-Member (Serie S, Quelle: Order-ZIP 03d53909…6edc5)

- S01 00_ORDER.md (14642972…977e) — Auftrag, Scope A–H + SO/AB/SYM.
- S02 01_R47_05_ADJUDICATION.md (0efd4292…4dd7) — Parent-Adjudication, PR #494-Shas, R47-5-Befunde.
- S03 02_NAVIGATION_REGISTRY_R05.json (ed68389c…a34b) — aktive Route R47-06, R47-09-AB-Zustand.
- S04 03_AXIOM_FUSION_RESULTS.json (3772fa14…9295) — AXIOM-Witness (Seed 470601, numpy/PCG64), explorativ/exponiert.
- S05 04_SYMBIOSIS_PROTOCOL.md (fdc79f10…ae7d) — NS011..018, K0..K4, EGRR V0.1, SYM-Design.
- S06 05_SOURCE_REGISTER.md (35113cdc…bae8) — Order-eigenes Register P01..P05, S01..S08.
- S07 06_AXIOM_FUSION_WITNESS.py (da427f45…d633) — Referenzprogramm (gelesen, nicht importiert).
- S08 07_RETURN_CONTRACT.json (adfc5dd1…34cd) — 16 Pflichtdateien, Claim-Ceiling.
- S09 PARENT/R47_05_ORDER.zip (4b9b114b…6a25a, byte-identisch R47-5-Order).

## Primärquellen (P, direkt inspiziert — 9 Objekte)

- P01 ContinualSkillBench — arXiv 2608.03874 (v3 2026-10-15; 5 Domänen × 100 Aufgaben). Abstract-Level; keine NEXUS-Ergebnisse.
- P02 Cros et al., Split CI — arXiv 2403.03543 (2024-03-06). Primäres Abstract.
- P03 Reinhardt et al., Revisiting Split CI — arXiv 2501.07915 (2025-01-14): minimale Schranke = CI. Primäres Abstract.
- P04 Yang & Ding, Signal or Noise? — arXiv 2608.23067 (2026-08-24, primäres HTML): length-matched irrelevante Kontrolle; Gewinne nur für Teilmenge, Kosten/Regressionen in Web-Dev-Tasks. Nicht NEXUS-Ergebnisse.
- P05 TUF Specification v1.0.37 (theupdateframework.github.io, last modified 2026-10-08): Metadata-Trust-Root, Rollen/Thresholds, Rollback/Freeze. Software-Update-Provenanz ≠ wissenschaftliche Korrektheit; KEIN TUF-Compliance-Claim.
- P06 Piché, Online tests of Kalman filter consistency — DOI 10.1002/acs.2571 (IJACSP 30(1):115-124, 2016; University-Portal-Abstract): NIS online ohne wahren Zustand unter Modellannahmen; kein Mean-only-Zertifikat.
- P07 Van Loan, Computing integrals involving the matrix exponential — DOI 10.1109/TAC.1978.1101743 (1978). Bibliografischer Anker; Original-Volltext nicht auditiert.
- P08 van der Merwe & Wan, The Square-Root Unscented Kalman Filter — DOI 10.1109/ICASSP.2001.940586. Bibliografischer Anker + offene Review-Implementierung (PMC9899490); QR vs. Rank-Update/Downdate unterschieden; keine importierte Implementierung.
- P09 Agent Skill Evaluation and Evolution: Frameworks and Benchmarks — ACL Anthology 2026.findings-emnlp.1427 (EMNLP 2026 Findings; Index entdeckt, direkter Volltext-Fetch CACHE_MISS; zugehöriges Repo github.com/Cassie07/AgentSkill_Survey Index-Level). SOURCE_GAP für Vollpaper.

## Search-verifiziert, NICHT direkt inspiziert

- SWE-Skills-Bench — arXiv 2603.15401 (Abstract-Level aus Suchtreffern).
- Skill++: Routing-aware skill refinement — arXiv 2611.00544 (2026-10-31, Abstract).
- Erhaltene ältere Referenzen (R47-3/4/5-Fenster): RecurSciBench arXiv 2611.32508, 2610.25858, 2610.33024, SkillLearnBench 2604.20087, SkillOpt (github.com/microsoft/SkillOpt, MIT), GEPA (github.com/gepa-ai/gepa), Agent Skills spec (agentskills.io), SLSA/in-toto, OPA policy-testing, Dwork et al. 1506.02629.

## Quarantänen (erhalten, SEARCH_THEN_QUARANTINE)

- RSEClaw — SOURCE_GAP, nicht verifizierbar.
- HAC-DANIS — SOURCE_GAP, nicht verifizierbar.
- arXiv 2609.10750 (catastrophic forgetting in skill retrieval) — gefunden, nicht inspiziert, quarantine.

## Registrierungsregeln

Jede Quelle: exakte Version/DOI/Datum/ Abrufweg; „aktuell 7 Tage"-Präferenz wo relevant; published benchmark scores ≠ NEXUS-Ergebnisse; keine Compliance-Claims; Upstream-License/Commit/Dependencies nicht vollständig auditiert → keine Adoption.
