# R46-9 GLM R1 — Source Register (Domain E live research)

Retrieval window: 2026-11-29 (UTC). Budget: 12 search queries (used: 12), <= 20 primary objects (used: 13 opened/retrieved + order-package objects), 2 transient retries per route (used: 1 route-level retry after a sandbox memory limit), one integrated harness (03 runner), one correction target (prereg construction clarifications).

Access modes: SEARCH (index snippet), OPEN (direct primary retrieval). Search-index vs direct retrieval kept separate. No digest/byte hashes of external pages were obtainable via the available retrieval path except where stated -> UNKNOWN.

## Primary objects retrieved this round

| # | Source | Access | Type | Date (as observable) | Key content for this return |
|---|---|---|---|---|---|
| P01 | https://www.nexus-mobile.de/bodytwin/ | OPEN (direct primary fetch) | live project page | page date field 2026-11-15; content last_verified 2026-09-12 | canon V8.4.5; C1_DESCRIPTIVE_ONLY; promotion FALSE; phase5 FALSE; live_class AUTHORITATIVE_LIVE_SOT; 6 not_proven, 5 negative results; page's own principle "HASH-MATCH ≠ WISSENSCHAFTLICHE WAHRHEIT" |
| P02 | https://arxiv.org/abs/2611.03477 | SEARCH + snippet | preprint abstract | 2026-11-02 (registration) | HAC-DANIS: heteroskedasticity/autocorrelation-consistent NIS test for process-noise calibration; candidate status unchanged (QUARANTINE) |
| P03 | RFC 9530 ecosystem interop issue (activitypub-bot #346, digest member order) | SEARCH snippet | defect report | 2026 (issue) | digest verification order-dependence observed in practice -> M05/M06 acceptance falsifier |
| P04 | Universal-Commerce-Protocol conformance #129 (Content-Digest binding) | SEARCH snippet | defect report | 2026-08-25 signature spec | Content-Digest used to bind body to signature; missing digest -> rejection; supports digest-required policy |
| P05 | NIST AI RMF revision status (Whistic/SecurityBoulevard/Modulos summaries) | SEARCH snippets | indexed secondary | verified as of 2026-10/11 | AI RMF 1.0 still published, under revision; GenAI Profile; critical-infrastructure profile reported 2026-04-07 |
| P06 | SQLite WAL recovery practice (dev.to kill-writer experiment; sqlite.org docs lineage) | SEARCH snippets | community + docs | 2026-11 (article) | WAL recovery = read frames in order, stop at first invalid; consistent with R8 crash-test design |
| P07 | Android sensors overview / motion sensors (developer.android.com, de) | SEARCH snippets | official docs | current | onAccuracyChanged semantics; sensor timestamp in ns; event time vs delivery time distinction |
| P08 | Outbox pattern / idempotency literature (MVP Factory, DEV Community articles) | SEARCH snippets | community | 2026 | exactly-once requires consumer participation; supports NO distributed-exactly-once claim |
| P09 | Reproducibility news (NIH replication reminders; FORRT unique identification, Nov 25 2026) | SEARCH snippets | institutional/community | 2026-11-25 | replication/reproducibility governance active; supports Manifest II |
| P10 | Crash/fault-injection practice (MIT 6.824-style SIGKILL chaos tests, fycsql #14, t3-codemode #245) | SEARCH snippets | community/issues | 2026-11-26 | randomized SIGKILL crash-recovery testing as accepted practice; supports C-block test design |
| P11 | pykalman issue #222 (observation transpose bug) | SEARCH snippet | defect report | current | silent timestep dilation class of defects; supports strict dimension checks BEFORE semantic use |
| P12 | UKF landscape (multi-rate distributed UKF, HF papers; adaptive five-parameter fusion) | SEARCH snippets | mixed | 2026 | landscape-level; no material delta claimed (NO_MATERIAL_DELTA for novelty) |

## Quarantine and disposition

- P01: producer value CORROBORATED (V8.4.5, last_verified 2026-09-12) but page content itself stale; recorded, no live write.
- P02: HAC-DANIS remains QUARANTINE candidate; not integrated.
- P03/P04: adopted as concrete falsifiers in the M05/M06 acceptance rows (07 matrix).
- P05: MATERIAL for R47 manifest delta (revision status of a cited anchor).
- P12: NO_MATERIAL_DELTA recorded honestly (no forced novelty).

## Prior exposure statement

- Order-package members (13, byte-verified) and AXIOM's 02_R8_ADJUDICATION.md were read this round (they ARE the order).
- This lane authored the R46-8 GLM R1 return; own numbers are self-consistency anchors, not independent replications.
- No other expert's R46-9 return was available or consulted.

## Version/date precision

All external retrievals are snippet-level unless marked OPEN. Exact page revisions: UNKNOWN where not stated. No paywalled or authenticated source was accessed.
