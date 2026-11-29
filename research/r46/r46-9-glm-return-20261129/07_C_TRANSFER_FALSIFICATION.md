# C — End-to-End Transfer & Effect Evidence (final) — GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_C_TRANSFER_EFFECT_20261129_R0
STATUS=PASS_CANDIDATE (executed, Python 3.12.16; loopback 127.0.0.1 ephemeral ports; local SQLite WAL; own SIGKILL'd children; zero external effect)

## 1. Method
A NEW hardened local transfer reference was implemented for this round (canonical descriptor, server-side descriptor-bound grants, event identity = canonical payload with client key excluded, independent trust store, generation CAS, atomic budget ledger, RFC 9530 digest policy, dual-mode 304 handlers). Eleven pre-registered falsifiers were executed against it (plus exact-rational math checks). Original R46-8 artifacts were NOT modified; this reference is the correction target for the documented R46-8 acceptance-test defects (N18 lost-ACK, N24 generation tautology, N25 304 tautology, digest-optional).

## 2. Results (exact, from transfer_falsification_results.json; 13/13 PASS_CANDIDATE)
- H1-QD-ORACLE: ratio exactly 30001 (fractions-exact; independent of platform).
- H1-D06-PRECISION: recorded R46-8 constant = +1.0 ULP above nearest double to exact rational (machine-checked); COR-1 applied.
- C1-VALID-GRANT: COMMITTED_LOCAL with server-side descriptor-bound grant; C1-CALLER-GRANT: AUTH_UNBOUND_TO_DESCRIPTOR when only the caller supplies the grant.
- C5-PRE-DEDUP: identical descriptor retry → DEDUPLICATED_SAME_EVENT_KEY (one commit_seq).
- C2-FRESH-KEY: same logical event under fresh client key → CONFLICT_QUARANTINE_FRESH_KEY_SAME_EVENT (identity is payload-bound; the client key is not identity).
- C3-SUBSTITUTION: attacker replaces BOTH body and stored digest (self-consistent) → readback verdict TAMPERED (trust_binding_ok=false, semantic_ok=false). Falsifies "shared snapshot+digest remains valid independent evidence".
- C7-BUDGET: 64 racing reservations vs B=8 → exactly 8 RESERVED, 56 typed BUDGET_EXHAUSTED, ledger_active=8, no negative state (atomic under BEGIN IMMEDIATE concurrency).
- C4-304-INVARIANT (P-B3): real local HTTP server; first fetch 200 (ETag learned, source-time ns recorded); conditional fetch with EXPIRED source time: BUGGY mode returns 304 and the R46-8 test predicate `got304 and stime==first or got304` evaluates True (tautology reproduced dynamically, not only statically); HARDENED mode returns 200 with X-Source-Time-Valid=false and the hardened predicate correctly fails. Real before/after values recorded (e.g. 1795936901534403019 ns in both legs of the buggy path).
- C6A-PRE-COMMIT-KILL: SIGKILL before COMMIT → 0 rows (transaction rollback, no partial state).
- C6B-POST-COMMIT-KILL: SIGKILL after COMMIT → row survives (rows=1, generation=1); real generation-CAS executed: stale-CAS rowcount 0 (refused), current-CAS rowcount 1 (monotone gen→2).
- C5-LOST-ACK: server commits, client killed before reading ACK → client state UNKNOWN, reconcilable by event-identity query; server effect exactly once. Distributed exactly-once NOT claimed; semantics = at-least-once + identity dedup + UNKNOWN window.
- C8-RFC9530: structured `sha-256=:b64:` accepted (200); custom hex 400; missing digest 400 (require-digest policy, no silent bypass).

## 3. Relation to R46-8 defects
Each documented defect class now has an executed hardened counterpart with exact expected outcomes. The corrected acceptance tests (N18/N24/N25 analogues) are part of the reference implementation, executable from this return.

## 4. Boundaries
Local loopback only; no TLS, no authentication server, no multi-node consensus; no power-loss simulation beyond SIGKILL; no distributed exactly-once claim; recovery tested for the supported paths only. These are the declared limits of "integrationsreif" for M06/M07: candidate-ready for a local APP lane, physical/live lanes remain unauthorized and unvalidated.
