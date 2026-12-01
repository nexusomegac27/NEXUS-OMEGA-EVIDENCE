# 10 — AGENT-BORDER UPDATE CANDIDATE (R47-09-AB, issue #48 commission)

Status: DESIGN_ONLY candidate. Public deploy is a separate authority; no merge == deploy == WWW.

## Live census (2026-12-01, read-only)

- URL: https://www.nexus-mobile.de/ai/agent-border/
- Status: ACCESSIBLE; 18,180 characters retrieved; title "NEXUS//OMEGA Agent Border Control: Der Luftspalt".
- Observed in page text: C1 ceiling markers, WORM principle, API paths, issue #48 reference.
- Note: the literal string "CLAIM_AUTHORITY" was not re-confirmed by exact match in this census
  (contrast R47-08 census); the C1 ceiling and WORM markers were observed. Recorded honestly.

## Update candidate content (for separate authorized deployment)

1. R47-09 closeout state: FINAL_EXPERT_ROUND = R47-09; R47-10 SUPERSEDED_NOT_EXECUTED.
2. Final-round return index: GLM R1 return (this stack) with SHA-256 pointers; explicit note
   that external returns are recommendations, adoption = AXIOM x Cursor only.
3. Claim ceiling restated: C1_DESCRIPTIVE_ONLY everywhere; CLAIM_AUTHORITY remains NONE.
4. Symbiosis gate summary (G_FUS AND G_SO AND G_AB AND G_AUTH) as public-safe description.
5. OPPO LIVE: NOT authorized; SMT profiles named as purpose-derived candidates only.
6. WORM: page updates append-only with version + SHA-256 of previous page snapshot.

## Required update procedure (design)

- Staging copy -> backup of current live bytes (digest) -> atomic replace -> independent
  HTTP readback from desktop AND mobile -> rollback plan to prior digest -> separate authority
  sign-off. Any mismatch => typed rollback, no silent retry.

## SOURCE_GAP register

- Private authority store behind the public page: not accessible to experts (by design).
- Hostinger registry internals: not inspected (no access).
