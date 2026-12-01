# 13_SOURCE_REGISTER — R47-08 (GLM-R1-Lane) — 2026-12-01

## Primärquellen dieser Runde (Order-/Intake-Seite, inspiziert)

| ID | Quelle | Rolle |
| --- | --- | --- |
| S01 | Versiegeltes Order-Paket (Custody @ 74e6da92, Issue #50, ZIP 287.633 B, SHA `340e31d4…112`) | maßgeblicher Auftrag (A–H, 40 Designs) |
| S02 | Order-Mitglied `00_ORDER.md` (SHA `3ab27746…cfed`) | authoritative Prüfdesigns |
| S03 | Order-Mitglied `01_R47_07_CONTINUITY_EVIDENCE_DISPOSITION.md` (SHA `5695ac5f…ec5b`) | kausaler Anschluss, Evidenzgrenzen |
| S04 | Order-Mitglied `02_NAVIGATION_REGISTRY_R06.json` (SHA `69d6a12d…9c79`) | Labyrinth-Status, R47-10 SUPERSEDED |
| S05 | Order-Mitglied `03_R09_CLOSEOUT_CURSOR_CHECKPOINT.md` (SHA `b05c8bed…ab47`) | R09-/Cursor-Planung (PLANNING ONLY) |
| S06 | Order-Mitglied `04_CIA_ACE_PROTOCOL.md` (SHA `b7ddec77…ca47`) | CIA/ACE-Verträge |
| S07 | Order-Mitglied `06_RETURN_CONTRACT.json` (SHA `77300d01…0a47`) | Return-Struktur, 20 Pflichtdateien |
| S08 | Operator-Direktive 2026-12-01 (Upload, SHA `56a30d70…1440`) | Autorisierung dieser Sitzung |
| S09 | PARENT/R47_06_ORDER.zip (SHA `03d53909…6edc5`, byte-identisch zum R47-6-Order-Anker) | letzter versiegelter Vorgänger |
| S10 | R47-7-Runner, remote gelesen aus NEXUS-OMEGA-EVIDENCE, Branch `r47-07-return-glm-r1` (SHA `2ed6d491…74a0d`) | Byte-Kontinuität des FUS07-Kerns |

## Live-Census (inspiziert, read-only)

| ID | Quelle | Befund |
| --- | --- | --- |
| S11 | Agent-Border-Zielseite (nexus-mobile.de/ai/agent-border/, 18.180 Zeichen) | ACCESSIBLE; C1-Ceiling, CLAIM_AUTHORITY NONE, WORM-Prinzip, API-Pfade, SYNTHETIC-CANARY-Refuse-Klasse im Seitentext |

## Suchcensus 2026 (Suchtreffer mit Snippet verifiziert; Abstracts NICHT voll inspiziert)

| ID | Quelle | Relevanz |
| --- | --- | --- |
| S20 | arXiv:2610.02702 „Silent Dissent: LLM Agents That Yield to the Majority…" | CIA: Konformität trotz Dissent-Retention |
| S21 | arXiv:2611.37216 „Redundancy Is Not Independence: … Opinion Homogenization" | CIA: Fehlerkorrelation/Ensemble-Unabhängigkeit |
| S22 | arXiv:2606.00820 „Not All Flips Are Conformity: Decomposing Stance Convergence" | CIA: Revisions-Taxonomie (beneficial vs. conformity) |
| S23 | arXiv:2610.30769 „LLM Multi-Agent Systems Are Vulnerable to Herding…" | CIA: Herding/Cascades |
| S24 | arXiv:2610.14381 „ACED-Bench: … Causal Evidence" | ACE: Evidenzakquisition-Benchmark |
| S25 | arXiv:2605.12882 „CiteVQA: Evidence Attribution" | ACE: Attribution/Zitationstreue |
| S26 | arXiv:2611.05459 „Can LLMs Review the Scientific Literature? (102-Article Benchmark)" | ACE: Quellen-Unterstützung 50–90 % unvollständig |
| S27 | arXiv:2611.41125 „Biomedical Evidence Conflicts … Multi-Source QA" | ACE: Konfliktbehandlung |

## Fortgeführte Registereinträge (aus 05_SOURCE_REGISTER.md des Orders; keine neue Vollprüfung heute)

Hong & Page 2004 (doi:10.1073/pnas.0403723101); Lorenz et al. 2011 (doi:10.1073/pnas.1008636108); Van Loan 1978 (doi:10.1109/TAC.1978.1101743); van der Merwe/Wan 2001 (doi:10.1109/ICASSP.2001.940586); Piché (doi:10.1002/acs.2571); CI/SCI arXiv:2403.03543 / 2501.07915; GUM/VIM/NIST; TUF; SLSA/in-toto/OPA; SciFact (EMNLP 2020); DISCERN; numerische Misattribution (arXiv:2610.38691); W3C PROV-O; Nanopublications. Lizenz-/Commit-/Abhängigkeitsverifikation weiterhin PENDING (kein Compliance- oder Effikazinference).

## Quarantäne

RSEClaw/HAC-DANIS/arXiv:2609.10750-Quarantäne des Vorgängerregisters bleibt erhalten. Keine ungeprüften Fremdkomponenten übernommen (NO_MATERIAL_DELTA für externe Abhängigkeiten).
