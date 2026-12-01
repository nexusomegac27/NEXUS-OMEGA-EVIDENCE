# 12 — NEXT PHYSICAL PREREG DRAFT (R47-NEXT-PHYS-PREREG/r00)

Status: DRAFT ONLY. No new physical capture in R47-09. OPPO LIVE data only after Cursor
integration evidence AND a separate physical authorization. Android/device validation remains
required and has not happened.

## Stage 0 (first block after separate authorization)

1. SMT-P01 30 s diagnostic (both ACC + GYRO streams), purpose: sensor sanity, rate, gaps.
   Gate: coverage >= policy, no identity anomalies, drain + commit receipts valid.
2. Three separately sealed SMT-P02 120 s stationary sessions (no auto retry), purpose:
   repeatability of static diagnostics.
3. Explicit halt point: compare against historical R09 r00 root aggregates (ACC
   87.041/32.830/76.041 s; GYRO 86.941/32.720/75.931 s; nominal 120 s not achieved, cause
   UNKNOWN). If truncation recurs, STOP and diagnose; do NOT silently rerun or extend.

## Later stages (purpose-dependent, not default)

- SMT-P03 600 s for noise/autocorrelation/PSD; SMT-P04 3600 s exploratory Allan/temperature/
  drift. Durations justified per measurement purpose and uncertainty/EDF design; no universal
  timer duration. D1/D2/D3 and F4b/F4c/F5 remain separate.

## Preregistered analysis plan (draft)

- Primary endpoints: achieved duration vs window, sample rate median/p95 dt, gap counts vs
  50 ms provisional policy, drain/commit receipt validity, raw digest crossbinding.
- Exploratory: overlapping Allan (with EDF caution), stationary residuals. Allan family
  NIST SP1065 framing; smartphone MEMS context (10.3390/s23177609; 10.3390/s26154685).
- F4b (static known poses) and F4c (dynamic independent angle/rate/time reference): scope and
  preregistration only in this round; no physical parameter transfer; device pose != body pose.

## Hard constraints carried

No physical Q/R establishment, no physical NIS/NEES, no human pose proof, no hardware cause
inference from software evidence alone, no claim of metrological traceability without an
external reference.
