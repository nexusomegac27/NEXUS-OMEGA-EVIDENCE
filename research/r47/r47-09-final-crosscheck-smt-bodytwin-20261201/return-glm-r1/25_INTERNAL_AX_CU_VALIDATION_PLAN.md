# 25 — INTERNAL AXIOM x CURSOR VALIDATION PLAN (R47-09)

Independent final validation is internal. External returns (including this one) are
recommendations. No auto merge/deploy.

## Phase A — AXIOM independent scientific validation

1. Exact-byte rehash of this entire stack against 99_SHA256SUMS.txt; reject on any mismatch.
2. Source-scope check: every claim in 03/04/05 must map to a check ID in 21 or a [C] source in 14.
3. Mathematical oracles: independently recompute van Loan semigroup, Joseph algebra,
   Fisher rank, permutation null (21 rows) with own implementations; compare metrics in 23.
4. Critical regressions: revert any single counterprobe fix; the corresponding check must FAIL
   (mutation testing of the wire kernel).
5. Re-adjudicate carried items: R06 final reconciliation, R07 formal gap, formal counters.
6. Disposition per candidate in 06: confirm/reject/annotate; freeze the selective scope.

## Phase B — CURSOR real-path validation

1. CUR-00: production census of actual paths; backup; verify no expert assumptions about
   production layout were imported (all target_path UNKNOWN_UNTIL_CENSUS).
2. CUR-01: map FW modules to real paths; freeze interfaces (19) and tests (21); freeze
   authority/grant semantics.
3. CUR-02: implement accepted-scoped candidates on an isolated branch (order in 11).
4. CUR-03: real build + negative tests + E2E + recovery + rollback + readback, including
   real OS process kill and real HTTP/SQLite (explicitly NOT_RUN by experts).
5. Mutation discipline: each accepted component must have its targeted mutant FAIL.

## Phase C — Joint reconciliation

1. Conflict ledger walk (13): resolve or scope each entry; no silent closure.
2. Checkpoint reconciliation: bind R47-BT-SYM-CP-0001/r00 only after A+B complete and rehash.
3. Agent-Border update (10) with separate authorized public-safe deploy + independent
   desktop/mobile live verification.
4. Release decision: selective integration list, migration/backup/rollback with observed
   effects; then, and only then, OPPO Stage0 per 12 under separate physical authorization.

## Failure handling

- Any divergent replay SHA, any failed mutant expectation, any unverifiable source => typed
  blocker in 13-style ledger; stop affected lane only; continue others.
