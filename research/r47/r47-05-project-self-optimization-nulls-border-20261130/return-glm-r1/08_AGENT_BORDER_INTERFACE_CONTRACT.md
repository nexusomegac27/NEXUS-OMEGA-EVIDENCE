# R47-05 GLM-R1 · 08_AGENT_BORDER_INTERFACE_CONTRACT — 2026-11-30

C1_DESCRIPTIVE_ONLY · DESIGN/LOCAL-FIXTURES-ONLY. Draft interface contract for the Agent-Border / GitHub submission boundary, designed per 04_AGENT_BORDER_R09_PLAN.md (order member) and evidenced by the AB05-01..10 witnesses (local mock pipeline, fail-closed, typed outcomes). No production/live WWW change, no registry mutation, no new write grants. Live surface status: CACHE_MISS (SOURCE_GAP, not downtime proof).

## 1. State separation (non-negotiable invariants)

- AGENT_REGISTERED != TASK_AUTHORIZED != EVIDENCE_VERIFIED != CANON_ADOPTED. Each transition is an explicit, typed, audited step; check-in only registers (AB05-08: checkIn=REGISTERED_ONLY, taskStarted=false).
- External Token Neutrality Law: the essential gate/recovery path must not depend on any external token. AB05-08: essential local validation path works with tokenDependency=NONE; fail-closed if local verification is impossible.
- Fail-closed everywhere: every rejection path is typed; unknown outcomes are typed UNKNOWN, never silently mapped to success.

## 2. Typed outcome vocabulary (AB05 evidence)

| Witness | Positive (nonvacuous) | Mutant detection |
|---------|----------------------|------------------|
| AB05-01 receipt identity | VERIFIED (bytes hash + scope id + signer id) | tamper -> VERIFY_FAIL |
| AB05-02 archive hardening | EXTRACT_OK on clean archive | PATH_TRAVERSAL_REJECTED / DUPLICATE_MEMBER_REJECTED / OVERSIZE_REJECTED / DEPTH_REJECTED |
| AB05-03 pointer mismatch | POINTER_OK | wrong root/round/parent/revision/authority -> POINTER_MISMATCH_REJECTED (5x) |
| AB05-04 replay/conflict | ACCEPTED; exact duplicate -> ACCEPT_ONCE_IDEMPOTENT | same ID changed payload -> PAYLOAD_CONFLICT + ledger entry |
| AB05-05 capability/lease | AUTHORIZED | UNAUTHORIZED_CAPABILITY_REJECTED / EXPIRED_GRANT_REJECTED / REVOKED_BETWEEN_VALIDATION_AND_EFFECT |
| AB05-06 public projection | recursive typed allowlist keeps public fields, strips secrets (root + nested) | leaking projector mutant detected |
| AB05-07 untrusted content inert | UNTRUSTED_INSTRUCTION_INERT; embedded instructions never executed | execution attempt -> CONTENT_QUARANTINED, no privilege, no escalation |
| AB05-08 check-in != task start | REGISTERED_ONLY; essential path LOCAL_VALIDATION_OK offline | token outage causes no essential-path failure |
| AB05-09 transport faults | ACKED on delivery | lost ACK/readback -> typed UNKNOWN, NO state mutation; idempotent retry -> ACKED |
| AB05-10 no auto-promotion | final state re-read and verified unchanged (mode VALIDATION_ONLY, policyVersion 1.0.0-r2, promoted=0, policyChanges=0, deliveries=4) | promotion -> PROMOTION_DENIED_NOT_AUTHORIZED; policy change -> POLICY_IMMUTABLE_BY_EXPERT |

## 3. Pipeline design (local prototype)

receipt -> identity verification (bytes hash, scope, signer) -> archive hardening -> pointer check (root/round/parent/revision/authority) -> quarantine of untrusted content (data, never instructions) -> capability/lease validation (revocation checked BETWEEN validation and effect) -> dedup/replay ledger (idempotent ACCEPT_ONCE, PAYLOAD_CONFLICT ledgered) -> typed public projection (recursive allowlist) -> bounded queue with OVERLOAD_REJECTED on overflow (deterministic local routing) -> authorized custodian adoption only (never automatic).

## 4. Validator comparison (design only)

- Minimal local validator (stdlib-style, as mocked here): fully sufficient for the typed outcomes above; auditable, dependency-free.
- OPA/Rego policy testing (S08) and SLSA v1.2 build provenance / GitHub artifact attestations (S06): candidate references for policy-as-code and provenance attestation at the actual API/worker boundary; NOT adopted here, no installs, no claims of certifying NEXUS from standards.
- Enforcement point: the actual API/worker boundary, never UI text or folder structure (registry GitHub metadata is metadata-only; no folder ACL boundary).

## 5. Governance

- GitHub draft candidate branch through authorized custodian only; no external-expert repo write, no merge (this round's EVIDENCE return follows the R47-1/3/4 return-branch precedent, custody repo untouched).
- No auto-start from check-in; no automatic task launch; no persistence; activation=false, task_auto_start=false, live webhook inactive — all preserved read-only as observed in the private registry @4f3d15b8cf0b1ebc668d189872db640b3a3e71ca.
- Comprehensive Agent-Border update remains R47-09-AB-O-0001/r00, PLANNED_OPERATOR_DIRECTIVE_BOUND_NOT_DISPATCHED (Issue #48); requirements delta in 09_R47_09_AB_UPDATE_REQUIREMENTS_DELTA.md.
