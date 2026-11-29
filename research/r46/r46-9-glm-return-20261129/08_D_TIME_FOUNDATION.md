# D — Time Foundation & Physical Reference (final) — GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_D_TIME_FOUNDATION_20261129_R0
STATUS=PARTIAL (consolidation PASS_CANDIDATE; physical measurement NOT_RUN by order; Kotlin/device runtimes unavailable)

## 1. Consolidated time semantics (source-pinned to R46-6/R46-7 adjudications)
Five time kinds remain strictly separated: EVENT (device-side occurrence), CAPTURE (sensor read), RECEIVE (intake arrival), PUBLICATION (evidence release), FETCH (consumer readback). No fresh transport implies fresh observation; clock-map VALIDITY is distinct from FRESHNESS; source time is never reset by fetch; unknown mapping is UNKNOWN, never guessed. The 304 invariant (07/C4) is the operational enforcement of "publication/fetch must not rewrite event time".

## 2. New literature anchors (live, quarantined by access level)
- Time-anchor: Detecting system clock manipulation in android — Forensic Science International: Digital Investigation 58:302191, September 2026 (SEARCH_INDEX_LEVEL; primary not fetched): device clock trust is an active forensic research problem; supports the R47 design decision that clock sources must be registry-bound with manipulation detection, not blindly trusted.
- Google TrustedTime API (developer documentation ecosystem, SEARCH_INDEX_LEVEL): infrastructure-anchored timekeeping to avoid trusting the device wall clock — candidate for the clock-source registry as a THIRD source kind alongside boot-monotonic and PTP/GPS, with its own validity/freshness semantics.

## 3. Preconditions for future physical OPPO measurements (stationary-run design, frozen position)
(a) technical readiness: clock-source registry populated with validity intervals; capture pipeline preserving L0 immutability; (b) finite diagnostic acquisition ONLY with separate owner approval (D1-D3 remain AWAITING_OWNER); (c) subsequent quality assessment distinct from acquisition; (d) dynamic reference kept distinct from stationary reference; device pose is never human body pose. Historical R21 7014/7004 aggregates remain custody-only; no NIS/NEES without prerequisites (F-A4). The 14 physical gates stay untouched (0/14); ALT_D stays ACTIVE.

## 4. NO_MATERIAL_DELTA statement for the physical line
No new physical evidence was intended or produced (governance: NEW_PHYSICAL_CAPTURE=NO). The delta this round is precision work: the 304-age-invariant enforcement and the ULP-level Qd correction belong to the time/consistency chain; both are documented in 07/04 and are prerequisites for later measurement credibility.
