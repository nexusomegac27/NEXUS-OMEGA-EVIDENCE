# R47-05 GLM-R1 · 11_SOURCE_REGISTER — 2026-11-30

All fetch dates 2026-11-30. Source families/roles preserved; SEARCH_THEN_QUARANTINE; no code executed from the internet; no installs.

## P — Project-internal primary sources (from order 05_SOURCE_REGISTER.md, preserved)

- P01 exact R47-04 predecessor embedded (order ZIP 4b9b114b…6a25a contains PARENT/R47_04_ORDER.zip 4d1d25ef…1f6a5, byte-identical, MATCH).
- P02 original local returns and replays in adjudication R47-04-A-0001 (8 inputs read/hashed there).
- P03 private registry @4f3d15b8cf0b1ebc668d189872db640b3a3e71ca README and named governance objects, read-only.
- P04 public Agent-Border www/non-www CACHE_MISS, scope gap (SOURCE_GAP).
- P05 public EVIDENCE PR #493 @9865d8d6f695aa0a004b883a2b159a783385fdf9 readback hashes verified by AXIOM; runner NOT_RUN by AXIOM; no public-write authorization inferred.

## S — External sources (order register S01–S09 preserved verbatim in scope)

- S01 Xu et al., RecurSciBench, https://arxiv.org/abs/2611.32508 (first submission 2026-11-24, primary HTML inspected): 24 evolved states, 20 common test tasks per state, aggregate gains -3.34%..+2.62%, half negative; task-level regressions can coexist with aggregate gain; within-type/cross-type/cross-domain frozen evaluation. No NEXUS inference. Own benchmark code/license not verified.
- S02 Chen et al., Are Self-Evolving Agents Continual Learners?, https://arxiv.org/abs/2610.25858 (2026-10-19, primary HTML): four shifting task streams, stability-plasticity tradeoff, global edit interference and retrieval collision; informed namespace/retention tests (SO05-06).
- S03 Yang et al., Evolving to Match Capabilities, https://arxiv.org/abs/2610.33024 (primary HTML, Oct 10 2026): source-specific skills help some models and hurt others (103 task-skill pairs, +31.1 vs -8.8 points per authors' abstract); capability adaptation tested with invariants, not model ranking.
- S04 Agent Skills specification, https://agentskills.io/specification (primary; SKILL.md YAML format, optional scripts/references/assets, metadata/compatibility; allowed-tools experimental, not actual authorization) + https://github.com/agentskills/agentskills (source candidate; AAIF donation Nov 4 2026). Used as format reference for 05_SKILL_CANDIDATE_CATALOG_AND_DIFFS.json (identities only).
- S05 https://github.com/microsoft/SkillOpt (MIT label, bounded text-space skill optimization; commit 6836eb2 Nov 28 2026), https://github.com/gepa-ai/gepa (reflective optimization), https://arxiv.org/abs/2604.20087 (SkillLearnBench); prior canonical sources RSE-Bench 2610.19910, Inventa 2611.21847, feedback-free 2611.25534, Dwork 1506.02629 preserved with prior scope, no new execution.
- S06 https://slsa.dev/spec/v1.2/build-provenance (current approved build provenance; in-toto attestation format; not scientific accuracy/authorization) + https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations (plan/repo applicability unresolved).
- S07 https://docs.github.com/en/actions/reference/security/secure-use (least privileges, untrusted checkout, pin actions, secrets; design only).
- S08 https://www.openpolicyagent.org/docs/policy-testing (Rego testing) + https://github.com/open-policy-agent/opa (Apache-2.0 label); compared against minimal local policy enforcement; no OPA deployment claim.
- S09 prior BIPM GUM/VIM, NIST calibration/gaps and ISO 16063-16 scoped refs from R47-04 preserved, not re-audited this round. Actual T0005 correction source-exact in AXIOM adjudication/witness (member 06_AXIOM_SO_NULLS_WITNESS.py, sha b38d6560…9b0c8).

## New sources found this round (GLM-R1 independent search)

- S10 Catastrophic forgetting in skill retrieval via synthetic-data fine-tuning, https://arxiv.org/abs/2609.10750 (search-verified this round): retrieval-side forgetting class; supports namespace-local memory candidate NS-012 and the retention witness design.
- S11 Skill++ routing-aware skill refinement, https://arxiv.org/abs/2611.00544 (search-verified this round): routing-aware refinement class; supports observable-features-only routing (PL-05, L-0004).

## Quarantines (preserved, unchanged)

- RSEClaw — QUARANTINE (SOURCE_GAP, no new evidence).
- HAC-DANIS (arXiv 2611.03477) — QUARANTINE (no new evidence).

## Usage rules

All external artifacts reference-only: no pinned upstream commit bytes, no license-bytes/transitive-deps/SBOM verification, no installs, no code execution from the internet. Standards and benchmarks are scope/security references only; no claim of certifying NEXUS from standards or external benchmarks. Independent contrary results actively sought; NO_MATERIAL_DELTA was not reached (material deltas present in F-01..F-12).
