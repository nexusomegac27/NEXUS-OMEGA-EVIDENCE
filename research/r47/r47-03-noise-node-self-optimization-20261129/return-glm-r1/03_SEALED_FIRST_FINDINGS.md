# R47-03 GLM R1 — SEALED FIRST FINDINGS (First Seal, BEFORE Peer Review)

Round: R47-03 (NOISE + SO sublane EGASO) · Lane: GLM R1 · Date of seal: 2026-11-29
Claim ceiling: **C1_DESCRIPTIVE_ONLY** · formal_credit: NONE · Peer exposure at sealing time: NONE

## Binding

- Preregistration (02_PREREGISTRATION.md) SHA-256: `74411d180687ed271605628bb06a309f4e89d889e5be48256a9b7ed837fa99b9` (FROZEN before first runner execution; pre-freeze corrections documented as D-06)
- Self-disclosure (00_SELF_DISCLOSURE.md) SHA-256: `7a3f23ac90d974205fca3946ead65d1e0e30ad0f3a600c7f49d12e61464f0526`
- Order ZIP SHA-256: `80f1d7da3977a38c8d73fa2312824373474b53a1a9d4c9bffbdb36dedbee14bc` (sidecar MATCH, 10/10 CRC OK, 9/9 member SHAs recomputed MATCH)
- Parent adjudication (R47-02-A-0001/r00) SHA-256: `12ddd13bbe4ae9faa855f010f9614e71b371aaec1f3b3c67c4c28bdb5268a983`
- Runner SHA-256: `52c057cf17d81a95ab08770c29bffe7f5dd540ec0fe5f3e2bcdc7dc00bed69ad`; Results: 15_RESULTS.json, **44/44 witnesses PASS, ALL_PREREG_CHECKS_PASS**

This seal is issued before any peer return of this round was accessible to this lane (peer exposure NONE). Any post-hoc edit of 00/02/14 after the accepted run invalidates the return.

## Headline findings (descriptive only; no confirmatory claims)

- **F-01 Window sensitivity is material for S01 ACC-Z**: lag-1 autocorrelation full window 0.8922 vs equal-first-30s window 0.2907 (|Δ| = 0.601). S02 (0.8640→0.8713) and S03 (0.1458→0.1535) are not materially window-sensitive. The "high autocorrelation" of S01 is therefore NOT an established invariant device constant; it is window-dependent (witness C-3, N-03).
- **F-02 OU does not win uniformly**: chronological 15s-fit/15s-score NLL deltas (IID minus OU): ACC-Z +0.0155 (S01), +2.1123 (S02), **−0.7121 (S03: simpler IID wins)**; GYRO-Z deltas are ~0 (|δ| < 0.001). No model-family preference is established; the AXIOM replay remains retrospective and not confirmatory (witness C-4).
- **F-03 Equal first-30s windows contain exactly 3006 ACC events per session** (block-wise consistent, witness C-2) — a descriptive batching/cadence regularity, not evidence of a physical constant.
- **F-04 M04-class reconstruction (R47-02-X-0003) fails the multiset conservation oracle on all three documented cases** (loss + duplicate reconstruction; documented duplicate-test "True" is a FALSE_ACCEPT). The instrumented behavior is REPORTED, the implementation rejected (witness N-15, SO-T08).
- **F-05 Unguided self-revision (EGASO arm A1) shows holdout regression**: dev-set "improvement" (3/3 by dedup heuristic) collapses on holdout (2/3 conservation failures); arm A2 (typed RETRANSMISSION/OBSERVATION, conserving) holds 3/3 on dev and holdout. Verdict: REJECT A1, A2 is the only admissible candidate class (witness SO-T06). LLM-driven arms are honestly NOT_RUN (deterministic prototype only).
- **F-06 Naive iid standard errors understate uncertainty under AR(1) dependence**: MC fixture (ρ=0.9, n=1000, 2000 reps, seed 47011) gives empirical/naive SE ratio 3.34; iid 95% CI coverage 0.9425 vs AR(1) coverage 0.34 (witnesses N-12, N-06). Correlation-aware SEs are mandatory for any R47-04 metrology statistics.
- **F-07 Gap-aware estimators are required under irregular sampling**: with 30% random deletions, the naive adjacent-pair lag-1 is biased down (0.7503 vs truth 0.8); gap-excluded estimator (pairs spanning missing samples removed, dt > 1.5×median) recovers 0.7926. A dt>5×median threshold alone is insufficient under high missingness (witness N-04). Allan/PSD at tau beyond gap/duration support must return typed REFUSE_UNSUPPORTED (witness N-13).
- **F-08 No physical noise model parameters**: NIS/NEES = NOT_COMPUTED; physical Q/R = NOT_ESTABLISHED. Covariance and dependence structure remain descriptive; no calibration claim is made (06 file, limits).
- **F-09 Drift is not identifiable from a single short series** (apparent t-stat 0.79 < 3 in the synthetic fixture; witness N-09) — any drift claim requires independent references (R47-04 scope).
- **F-10 Selective missingness biases block statistics** (mean shift 0.33 selective vs 0.018 MCAR in fixture; count conservation observed+removed=produced enforced exactly; witness N-10) — imputation without sequence numbers is inadmissible.

## Negative / quarantine items

- HAC-DANIS (arXiv:2611.03477) remains **QUARANTINE** (abstract-level only for this lane; no NEXUS performance values imported).
- 06_R47_NOISE_REPLAY.py NOT_RUN by expert (no NumPy/SciPy; private parent bytes not provided) — D-03; AXIOM's own replay stdout is used as a classified REPORTED source only.
- No external time attestation available; R47-OBS-0001 (operator movement attestation) preserved without causal attribution (A-3).

Deviations: D-01..D-06 as registered in 15_RESULTS.json. Append-only; no redefinition of historical failures (R47-02 errors preserved in 10_CLAIM_EVIDENCE_CONFLICT_LEDGER.json).
