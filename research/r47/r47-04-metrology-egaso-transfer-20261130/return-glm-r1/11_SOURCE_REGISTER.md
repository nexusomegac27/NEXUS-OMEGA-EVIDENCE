# R47-04 GLM-R1 · 11_SOURCE_REGISTER — observed 2026-11-30 (fetch dates all 2026-11-30)

Prior identities preserved: P01 prior PV order exact embedded; P02 root private hash c0691c7f…; P03 final GLM PV archive (7a666091…) and GROK Markdown (6ade1299…) identities from adjudication, no private upload.

Metrology primary sources
- S01 BIPM VIM 2.41 https://jcgm.bipm.org/vim/en/2.41.html and NIST https://www.nist.gov/metrology/metrological-traceability — traceability via documented calibration chain, each contributing uncertainty; not an adequacy guarantee.
- S02 BIPM guides https://www.bipm.org/en/web/guest/publications/guides; GUM-5:2026 https://www.bipm.org/en/doi/10.59161/jcgmgum-5-2026 — DIRECTLY INSPECTED (title/abstract/scope); GUM100 Amd1 DOI 10.59161/PPDI3267, GUM6:2020, JCGM 101/102 index and scope only.
- S03 Strait/Allen/Gaitan, May 2026, NIST https://www.nist.gov/publications/low-frequency-calibration-accelerometers-rotation-gravitational-field-nist, DOI 10.1088/1681-7575/ae5193 — DIRECTLY INSPECTED; 3 MEMS, lab rotation 0.01–1.5 Hz; no transfer of numerical accuracy.
- S04 Geist/Gaitan 2022 https://www.nist.gov/publications/type-b-uncertainty-analysis-gravity-based-determinations-triaxial-accelerometer DOI 10.6028/jres.126.038 — abstract verified via search; Type-B fixture/gimbal/step errors.
- S05 NIST constant-rotation model https://www.nist.gov/publications/calibration-triaxial-accelerometers-constant-rotation-gravitational-field DOI 10.1016/j.measurement.2021.110528 — reference only.
- S06 ISO 16063-16:2014 https://www.iso.org/standard/57642.html catalog scope; Tedaldi/Pretto/Menegatti 2014 DOI 10.1109/ICRA.2014.6907297, PDF https://albertopretto.altervista.org/papers/tpm_icra2014.pdf — located via search; multi-position assumptions.
- S07 Howe/Schlossberger 2022 https://www.nist.gov/publications/characterizing-frequency-stability-measurements-having-multiple-data-gaps DOI 10.1109/TUFFC.2021.3137425 — gaps impact Allan; no universal MEMS imputation rule.

SO / agent-literature (reference-only, no adoption)
- S08 Bayesian microaccelerometer DOI 10.3390/act15120624 — QUARANTINE (index only, direct retrieval failed, last-7-days window).
- S09 Yu et al., 14 Oct 2026, RSE-Bench https://arxiv.org/abs/2610.19910 — DIRECTLY INSPECTED (abs page); noise during learning vs input-side noise at evaluation; RSEClaw https://github.com/yutao1024/RSEClaw direct 404 → SOURCE_GAP.
- S10 Dwork et al. 2015 https://arxiv.org/abs/1506.02629 — DIRECTLY INSPECTED (v2, 25 Sep 2015); adaptive holdout reuse overfits.
- S11 Inventa https://arxiv.org/abs/2611.21847 (16 Nov 2026) — DIRECTLY INSPECTED; code/license unverified.
- S12 Feedback-free self-evolution https://arxiv.org/abs/2611.25534 (19 Nov 2026) — DIRECTLY INSPECTED; avg −15pp after 30 generations, no universal conclusion.
- S13 SkillOpt https://github.com/microsoft/SkillOpt (official confirmed) + https://microsoft.github.io/SkillOpt/ — DIRECTLY INSPECTED; bounded edit/validation-gated updates.
- S14 SkillLearnBench https://arxiv.org/abs/2604.20087 + https://github.com/cxcscmu/SkillLearnBench; GEPA https://github.com/gepa-ai/gepa (DIRECTLY INSPECTED); Paper2Agent https://github.com/jmiao24/Paper2Agent; OpenEvolve https://github.com/algorithmicsuperintelligence/openevolve; OpenHands https://github.com/OpenHands/software-agent-sdk — prior references; commits/licenses not pinned this turn.
- S15 HAC-DANIS https://arxiv.org/abs/2611.03477 — QUARANTINE (direct access failed AXIOM and this lane).

Status summary: 12 fetched objects recorded in harness input (5 Nov-2026 primaries: S02 GUM-5:2026, S03 NIST 2026, S09, S11, S12); quarantines S08/S15; SOURCE_GAP S09-code. No new physical or agent-efficacy claims from literature.
