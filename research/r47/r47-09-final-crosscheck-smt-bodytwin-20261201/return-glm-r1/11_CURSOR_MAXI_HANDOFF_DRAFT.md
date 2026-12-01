# 11 — CURSOR MAXI HANDOFF DRAFT (R47-09-CURSOR-HANDOFF/r00)

Draft for the separate Cursor issue AFTER AXIOM independent adjudication and scope freeze.
No direct dispatch by this artifact. CURSOR_ACTION_NOW = NONE.

## Preconditions

- AXIOM: exact-byte rehash of this stack, source-scope check, mathematical oracle spot checks,
  critical regressions (the 12 counterprobes must FAIL in the mutant direction if reverted).
- Scope freeze: selective list of ACCEPT_SCOPED candidates (06) is the only integration scope.

## Cursor steps (from the R0 order, mapped to this return)

- CUR-00 rehash/source census/backup: verify 99_SHA256SUMS.txt of this stack; census actual
  production paths; backup before any change. Target paths: UNKNOWN_UNTIL_CENSUS (declared).
- CUR-01 exact paths/interface/test and grant freeze: map FW modules (19) to real paths;
  freeze test IDs from 21; freeze authority/grant semantics (kernel in 22, section WIRE).
- CUR-02 implement accepted-scoped candidates on an isolated branch: order:
  (1) FW-01 ledger primitives, (2) FW-07 wire kernel + counterprobe regressions,
  (3) FW-08 journal/recovery, (4) FW-04 fusion core, (5) FW-03 metrology receipts,
  (6) FW-05 EGASO/EGRR, (7) FW-06 CIA/ACE mechanics, (8) FW-02 SMT reference + adapter
  (SMT only after its own acceptance), (9) FW-09 gate wiring last.
- CUR-03 actual build/negative/E2E/recovery/rollback/readback: run 22 runner in-repo;
  run each counterprobe as a negative test against the mutant; real process kill and real
  HTTP/SQLite belong HERE (not in the expert sandbox).
- CUR-04 Agent-Border full update with separate authorized public-safe deploy + independent
  live verification (per 10).
- CUR-05 return + checkpoint reconciliation: bind R47-BT-SYM-CP-0001/r00 only after CUR-03.

## Migration / backup / rollback

- Every step: backup current bytes (digest), atomic replace, independent readback, typed
  rollback to prior digest on mismatch. Never create an active candidate from a rejected or
  never-adopted object (SYS09-05 semantics).

## What NOT to hand to Cursor

See 24_DO_NOT_IMPLEMENT_REGISTER.json. In particular: no LLM arms without separate
authorization, no Android device actions, no public writes, no auto-merge/deploy.
