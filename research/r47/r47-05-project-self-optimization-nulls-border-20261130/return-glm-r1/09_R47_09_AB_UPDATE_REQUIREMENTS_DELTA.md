# R47-05 GLM-R1 · 09_R47_09_AB_UPDATE_REQUIREMENTS_DELTA — PLANNING ONLY, 2026-11-30

Status: R47-09-AB-O-0001/r00 remains PLANNED_OPERATOR_DIRECTIVE_BOUND_NOT_DISPATCHED (Issue #48). This document is a planning-only requirements delta gathered during R47-05; it dispatches nothing, changes nothing live, and does not unlock any round.

## Inputs observed this round (read-only)

- Private NEXUS-OMEGA-AGENT-REGISTRY @4f3d15b8cf0b1ebc668d189872db640b3a3e71ca (read-only): automation false, task_auto_start false, check-in registration/assignment only, live webhook inactive, trusted ingress not shipped, Hostinger canonical policy/results pointer, GitHub metadata-only registry, no folder ACL boundary.
- Public Agent-Border https://www.nexus-mobile.de/ai/agent-border/ : CACHE_MISS on both www and non-www this lane (and in the R47-04 adjudication); SOURCE_GAP, not downtime proof; evidence main tree has no matching filenames, account code search zero — live source parity gap.
- 04_AGENT_BORDER_R09_PLAN.md (order member, sha 54b87aef…f3e3b) defines the R09 plan surface.

## Requirements delta for the future R47-09 update order (proposals only)

1. Typed outcome vocabulary at the boundary: adopt the AB05-tested set (VERIFY_FAIL, POINTER_MISMATCH_REJECTED, PAYLOAD_CONFLICT, ACCEPT_ONCE_IDEMPOTENT, OVERLOAD_REJECTED, UNSUPPORTED_TAU-style typed refusals) as the contract for the API/worker layer.
2. State machine enforcement: AGENT_REGISTERED -> TASK_AUTHORIZED -> EVIDENCE_VERIFIED -> CANON_ADOPTED as separate audited transitions; check-in must remain registration-only; no auto-start.
3. External token neutrality: essential gate and recovery path independent of external tokens (AB05-08 evidence); fail-closed on missing local verification.
4. Archive hardening: path traversal, duplicate members, oversize, over-deep nesting typed rejects before any member is trusted.
5. Replay/ledger semantics: idempotent exact replay (ACCEPT_ONCE), PAYLOAD_CONFLICT for same ID + changed payload, append-only conflict ledger.
6. Revocation between validation and effect must be checked (AB05-05) — capability/lease revalidation immediately before effect.
7. Untrusted content is data: embedded instructions in submissions never execute (AB05-07); quarantine path.
8. Public projection: recursive typed allowlist for anything projected publicly; no secrets/private IDs in discovery material.
9. Provenance option: SLSA v1.2 / GitHub artifact attestations as candidate provenance mechanism for accepted packages (S06); enforce at the worker boundary, not UI.
10. Observability: p50/p95/p99 receipt->classify->enqueue latency and overload behavior on real hardware (SO05-12 is sandbox-local only and must be re-measured at R47-09).
11. Live source parity: the CACHE_MISS/SOURCE_GAP on the live page must be resolved before any update is commissioned; live bytes read-back is a prerequisite, not an assumption.
12. Custodian model: an authorized custodian (not external experts) owns draft candidate branches, merges, and policy changes; experts get no write grants.

## Hard constraints (unchanged)

No live update, no current dispatch, no registry/Hostinger/public mutation, no new write grants, no merge by experts. The operator commissions the actual R47-09 update order separately after R47-09 adjudication.
