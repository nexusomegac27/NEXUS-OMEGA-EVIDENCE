# 18 — FRAMEWORK ARCHITECTURE (R47-09-FW)

## Module graph (dependencies point downward)

```
                FW-01 EVIDENCE & CUSTODY (ledger, manifests, digests)
                  |                \
                  v                 \
        FW-02 TEMPORAL & SMT         \
        (event-time windows,          \
         receipts, drain/commit)       \
                  |                     \
                  v                      \
        FW-03 METROLOGY            FW-06 CIA & ACE
        (coverage, identifiability, (provenance mechanics,
         uncertainty, info rank)     extraction falsifiers)
                  |                     |
                  v                     |
        FW-04 FUSION                    |
        (variable-dt oracles,           |
         Joseph, typed failures,        |
         NIS/NEES)                      |
                  |                     |
                  v                     v
        FW-05 EGASO & EGRR ------------+
        (frozen skill snapshots,
         retention, negative transfer,
         bounded queue)
                  |
                  v
        FW-07 WIRE & AGENT-BORDER
        (strict schema, quarantine, evaluator != authority,
         grant-bound effects, 12 counterprobe regressions)
                  |
                  v
        FW-08 SYSTEM & RECOVERY
        (two-phase journal, fence, exact restoration, readback)
                  |
                  v
        FW-09 BODY_TWIN & SYMBIOSIS
        (G_FUS AND G_SO AND G_AB AND G_AUTH -> adopt;
         checkpoint candidate R47-BT-SYM-CP-0001/r00)
```

## Vertical slice data flow (as executed)

1. synthetic capture fixtures (seeded) -> 2. SMT session receipts (window, drain, digest) ->
3. metrology receipts (rate, gaps, Allan) -> 4. fusion oracle chain (semigroup, Joseph,
moments, consistency) -> 5. transfer/retention with cost controls -> 6. provenance mechanics ->
7. strict ingress -> quarantine -> independent evaluator verdict -> authority grant check ->
8. staged/committed effect with fence -> independent readback -> exact restoration on rollback
-> 9. four-gate adoption decision, persisted and restorable.

## Design principles

- Each boundary individually falsifiable (every check has an expected value fixed in advance).
- Source bytes vs derived data distinct; every identity is a SHA-256 over exact bytes.
- Failure semantics typed, never silent: NON_PD/NON_FINITE/NON_SYMMETRIC, DRAIN_TIMEOUT,
  INTERRUPTED, OVERLOAD_DROP, QUARANTINE_BLOCKED, FENCE_REJECTED, GRANT_*_MISMATCH.
- Rollback never fabricates history: exact historical bytes only.
- Alternative decomposition: a smaller valid architecture is acceptable if it preserves the
  requirement coverage in 21; no mandated runtime coupling between modules.
