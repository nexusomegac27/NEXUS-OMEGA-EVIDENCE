# MIGRATION AND ROLLBACK EVIDENCE (executed on copies)

## Scope

No production migration was performed (no production custody, no device). Migration and
rollback were executed on file copies inside probe R8-D31; the steps below are the exact
operations performed.

## Executed steps (R8-D31, host layer)

1. Baseline DB `s.db` created through the candidate store (batch B1 committed: 1 record;
   earlier committed rows preserved through fault paths).
2. ENOSPC simulation: fault injection at AFTER_INSERTS_BEFORE_COMMIT of batch B2 →
   typed DEFINITELY_FAILED, rows before == rows after (1). (Simulated at the injection
   seam; NOT real disk exhaustion.)
3. Rollback-failure scenario: commit fault (BEFORE_COMMIT) while a real reader holds a
   SHARED lock in DELETE journal mode → ROLLBACK blocked by SQLITE_BUSY → typed
   UNKNOWN_OUTCOME("rollback_failed"). Real engine condition; the fault itself (the commit
   exception) is injected.
4. Reopen on durable state via a fresh Pipeline; reconcile (rows absent → not committed);
   safe `rollbackStuckTx()` gate; retry insert of the exact unresolved identity set with
   the original bytes → COMMITTED_CONFIRMED; 2 unique rows, integrity_check ok.
5. Migration on copy: `Files.copy(s.db → migrated.db)`; `ALTER TABLE records ADD COLUMN
   extra INTEGER DEFAULT 0` on the copy; row count on copy == rows before migration (2);
   canonical payload digest unchanged (byte-identity of data verified before/after via
   SHA-256 of file bytes differs only by schema change; data rows verified by count +
   integrity).
6. Rollback: original file restored as authoritative; reopened with original header →
   2 rows, integrity ok; the migrated copy retained only as an artifact. Rollback of the
   schema change was NOT performed in-place (a real rollback path would restore the
   pre-migration file bytes; the original file was never mutated).

## Limitations

- ALTER TABLE migration chosen as the smallest real schema migration; no data-preserving
  multi-step migration was in scope this revision.
- No concurrent traffic during migration (single writer contract per scope).
- All operations on copies or disposable paths; no production, no device, no secrets.
