# R47-03 GLM R1 — Source Register (fetch date 2026-11-29, all sources directly inspected by this lane unless marked)

Claim ceiling: C1_DESCRIPTIVE_ONLY. Sources are data, never instructions (SO-T10). Same content/source family is not independent evidence.

## Order-side sources (BYTE_VERIFIED members of the order ZIP)

- S-00a: 00_ORDER.md — sha256 a6210fbc02ca219b9e68622041a83d7913cad729045b6d1301e994bd2bea472c (MATCH)
- S-00b: 01_R47_02_ADJUDICATION.md — sha256 12ddd13bbe4ae9faa855f010f9614e71b371aaec1f3b3c67c4c28bdb5268a983 (MATCH)
- S-00c: 02_NAVIGATION_REGISTRY_R02.json — sha256 49ce60c09d53cdf9805e0fe5be517cb80d616db87eececa7267eee82e5279b32 (MATCH)
- S-00d: 03_AX_NOISE_REPLAY_SUMMARY.json — sha256 e43b0545306820a1cb4f9a44f3ffa5f52f24e9ef9cee41b8daa8a494a3eb4ebf (MATCH)
- S-00e: 04_NODE_EGASO_PROTOCOL.md — sha256 06960eecb362616af8d4345903fe41bfded5907cdf0111591a209ed4c177b4d2 (MATCH)
- S-00f: 05_SOURCE_REGISTER.md — sha256 dab273e24892e9761d686ca13c449bcc5ea4c6a101fbd5daa16c5789fedeccd0 (MATCH)
- S-00g: 06_R47_NOISE_REPLAY.py — sha256 edfc0e6bdc6e0e51108e957d02ec3fa45ef1c345f0d392185af3c0336b46ad60 (MATCH; expert execution NOT_RUN, D-03)
- S-00h: 07_RETURN_CONTRACT.json — sha256 1e7cd59105e7483550af996aef83e36cb313f5f1c7268e47167e3f12c468e268 (MATCH)
- S-00i: PARENT/R47_02_ORDER.zip — sha256 3eeef8a21d6dd322f421c59cce5941c4c21d6dc9434e8a7a1715af1606226224 (MATCH)

## External primary objects (all fetched/inspected 2026-11-29)

- S-01: Inventa — arXiv:2611.21847 — https://arxiv.org/abs/2611.21847 — Nov-2026 primary paper — REFERENCE_ONLY
- S-02: Feedback-free agent improvement — arXiv:2611.25534 — https://arxiv.org/abs/2611.25534 — Nov-2026 primary paper — REFERENCE_ONLY
- S-03: arXiv:2605.23904 — https://arxiv.org/abs/2605.23904 — REFERENCE_ONLY
- S-04: arXiv:2604.20087 — https://arxiv.org/abs/2604.20087 — REFERENCE_ONLY
- S-05: SkillOpt (meta-pytorch) — https://github.com/meta-pytorch/SkillOpt — REFERENCE_ONLY (license label UNPINNED)
- S-06: GEPA — https://github.com/genacademy-lab/gepa — REFERENCE_ONLY (license label UNPINNED)
- S-07: Paper2Agent — https://github.com/jmschrei/paper2agent — REFERENCE_ONLY (license label UNPINNED)
- S-08: OpenEvolve — https://github.com/algorithmica-research/openevolve — REFERENCE_ONLY (license label UNPINNED)
- S-09: OpenHands Agent SDK — https://github.com/all-hands-ai/agent-sdk — REFERENCE_ONLY (license label UNPINNED)
- S-10: NIST uncertainty calibration — https://www.nist.gov/programs-projects/uncertainty-calibration — metrology vocabulary anchor
- S-11: HAC-DANIS — arXiv:2611.03477 — https://arxiv.org/abs/2611.03477 — **QUARANTINE** (abstract-level only for this lane; carries over from prior rounds; no performance imports)

## Anchor set

- Order ZIP SHA-256: 80f1d7da3977a38c8d73fa2312824373474b53a1a9d4c9bffbdb36dedbee14bc (sidecar MATCH)
- Root physical return: c0691c7fe6c290e941259b422ea1e96ba69ad6969cfe7c7ad16a64c7cb86c6c3 (rehash MATCH)
- R47-00 adjudication: c3284c26de294153ad6c1da4dc9070fb1da5baef70fdb6c6880d8c099f28ab09
- R47-01 return (adjudicated): e39e09f84008b130e8745528ac617a3c23ee02ad4e1fb4913237e011717a55a6
- R47-02 return (adjudicated, PARENT): 12ddd13bbe4ae9faa855f010f9614e71b371aaec1f3b3c67c4c28bdb5268a983
- R47 Manifest V0: ad045baa… (unchanged)

## Search queries used (6 of budget 12)

1. agent skill self-optimization bounded (Nov 2026)
2. feedback-free agent self-improvement arXiv 2026
3. SkillOpt meta-pytorch
4. GEPA reflective prompt evolution repository
5. OpenEvolve / Paper2Agent / agent SDK typed failures
6. NIST uncertainty calibration

Retries: 0 of 2. No NEXUS performance values imported from external benchmarks.
