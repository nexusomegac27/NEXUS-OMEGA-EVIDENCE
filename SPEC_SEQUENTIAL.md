# SEQUENTIAL SPECIFICATION AND STATE MODELS — R8 candidate (com.nexusomega.r8)

## 1. Sequential specification (single-scope linearization point set)

Operations (each has ONE linearization point inside its synchronized section):

| Op | Precondition | Effect | Linearization point |
|---|---|---|---|
| offer(raw, t_arrival) | state OPEN, or STOP bound and t_arrival < cutoff | typed reject / ledger classify / gate reserve | ledger entry insert (synchronized) or post-cutoff rejection |
| commitBatch(id, entries) | entries reserved-emitted, no terminal fence | tx BEGIN IMMEDIATE → per-row insert/conflict → COMMIT → fresh reconcile | conn.commit() returns |
| retryBatch(id, entries) | entries UNRESOLVED/PENDING | reconcile actual bytes → fresh insert of exact set | commit of retry tx |
| stop(t_stop, gen) | state OPEN | freeze flush expectations, cutoff = t_stop | state := STOP_BOUND_DRAINING |
| onFlushCompleted(sensor, gen, reqId) | post-request only | observed-set insert (dup/stale/unexpected audited) | observedAcks.add |
| drainGate | STOP bound | terminal watermark release of all buffered in K order | each release |
| seal(receipt) | all preconditions | atomic terminal tx + post-commit re-read | receipt+fence COMMIT, then fresh re-read verified |

History rule (C11/D25): for every history H, the projection per scope is consistent with
the above sequential spec; commit-after-failed-commit paths classify via engine-truth
probe; no operation returns success before its linearization point has produced durable
evidence (fresh connection read-back for commits and terminal seals).

## 2. SessionOwner state model

```
OPEN ──stop(t)──▶ STOP_BOUND_DRAINING ──preconditions ok──▶ SEAL_ELIGIBLE ──terminal tx verified──▶ TERMINAL_SUCCESS
  │                      │                                     │
  │                      │ preconditions fail ──▶ (state UNCHANGED; SealRefusal; NOTHING written)
  │                      │            (refused seal is NOT a terminal transition; later valid progress allowed)
  └── seal before stop ──▶ SealRefusal(STOP_NOT_BOUND); nothing written
```

Seal preconditions (all evaluated from durable/observable state; NO free booleans):
STOP bound; exact post-request ACK set == frozen expectation set; drain barrier proven
(gate buffer empty); no sticky gate overflow; ledger balance: no PENDING, no UNRESOLVED,
no sticky conflicts; time window: every COMMITTED event T0 ∈ [start, min(deadline, stop));
snapshot (count, canonical payload digest, data_version) consistent between ledger,
store readback and receipt.

## 3. Store transaction model

- Writer connections: `transaction_mode=IMMEDIATE`; journal DELETE; synchronous FULL;
  busy_timeout 5000; foreign_keys ON. Engine id + effective PRAGMAs recorded per batch receipt.
- BEGIN-BUSY (classified via beginImmediate): no active tx → DEFINITELY_FAILED(begin_busy),
  safe bounded retry of the whole begin.
- COMMIT-BUSY: engine truth probed via second-writer connection (BEGIN IMMEDIATE there
  fails ⇒ our tx still active) → bounded COMMIT retries → rollback; if rollback is BUSY
  (reader holds SHARED) → UNKNOWN_OUTCOME + poisoned connection recovery (forced rollback
  then close) at next use. If the second-writer probe SUCCEEDS ⇒ our tx ended ⇒
  UNKNOWN_OUTCOME + poisoned recovery. Either way: reconcile on fresh connection against
  ORIGINAL digests decides the durable truth; retry is safe only after rows-proven-absent
  (rollbackStuckTx gate inside insertBatch).
- Insert path: per-row existence check; identical bytes → binding (no new insert);
  different bytes → STICKY_CONFLICT + full rollback (sticky persists); INSERT rowcount
  must equal 1; no INSERT OR IGNORE; batch table binds batch_id ↔ ids_digest ↔ data_version.
- Terminal: refused seal writes NOTHING (precondition failure precedes any BEGIN);
  final tx = data_version check + in-tx fingerprint (count + canonical payload digest over
  actual BLOBs) + immutable header check + INSERT receipt + INSERT fence, one COMMIT;
  post-commit fresh connection re-reads receipt bytes, digest, fence, payload, integrity_check
  before reporting success; reopen with fence = read-only terminal (identical receipt bytes;
  insert/update/delete/second-seal blocked on all application paths).

## 4. Ledger invariants

U = C ⊔ R ⊔ P ⊔ X over concrete first identities (id → state map: structural disjointness),
independently re-validated by `Ledger.invariant()` (pairwise set intersection empty and
union == entries). Same I + same bytes = RETRY (attempts++, no new identity, no re-emission);
same I + different bytes = sticky CONFLICT attempt (never clears, survives commit/terminal);
invalid/foreign attempts live in separate audit domains and never enter U. Late records
bind their first identity at rejection and live in R.

## 5. Reorder gate

Per-event highwater H over K=(t0,stream,seq); inclusive release of all buffered with
t0 ≤ H.t0 − W in ascending K order; late judgement against the fully RELEASED frontier key
(new identity with K ≤ frontier → REJECTED); identical-emitted retries/conflicts audited,
never re-emitted; bounded capacity → sticky overflow + explicit reject; drain = terminal
watermark releasing everything in K order. Partition invariance: same arrival sequence in
any chunking yields identical emissions AND dispositions (per-event processing inside the
batch API).
