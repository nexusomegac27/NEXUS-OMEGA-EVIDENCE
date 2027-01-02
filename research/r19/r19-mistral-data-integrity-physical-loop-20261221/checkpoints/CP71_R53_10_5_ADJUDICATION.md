# Ω AXIOM · CP71 / R53.10.5 · 2026-12-30
PARTIAL_WITH_EXACT_ACTION · C1_DESCRIPTIVE_ONLY. Accept the atomic writer change for continued isolated engineering. No activation or release.

AXIOM checked three archive layers (9/6/17 entries), CRC, detached sums, repeated copies and both manifests (5+16), recalculated both check-name hashes and tallies and reconciled reported counts. Runtime, APKs, patch, host tests and private raw pulls remain MISTRAL evidence. Source and artifact fingerprints in the [observation](../experiments/gnomon/CP71_R53_10_5_AXIOM_OBSERVATION.json).

MISTRAL reproduced splitting on the baseline, reported one durable group of eight after the change, eight groups under the splitting mutant and exceptional futures on injected failure. 74 focused host tests and 7 baseline controls reported successful. Each 30 s service arm had 25 PASS, no FAIL and one NOT_RUN. Wall-clock terminal deltas 3324/3187 ms cannot certify monotonic deadline to SEAL_OK. Session-state summary fields were null, so preserve the explicit database and preferences witnesses separately. Single-segment evidence leaves the rotation crossing open.

| Measure | A base | B atomic |
|---|---:|---:|
| Received = committed + stopped before admission | 6007 = 5996 + 11 | 6012 = 5999 + 13 |
| Writer batches per reservation batch (aggregate) | 625/332 | 531/531 |
| Rows per reservation batch | 18.06 | 11.30 |
| SQLite commit batches | 94 | 94 |
| Writer queue peak (different job units) | 60 | 1 |
| Offload wait max, ms | 407 | 686 |
| Per-stream event gaps max, ms | 10/10 | 10/10 |

The queue now counts larger jobs. A 98.33% reduction in peak job count cannot establish comparable work reduction. Reservation batches increased 59.94%, writer batches dropped 15.04%, and peak offload wait rose 68.55%. These are single ordered observations. Do not sum potentially overlapping operations as transactions. The first CP70 V2 threshold was at 31.026 s. Neither capture reached that elapsed time. The key distinction is fewer rows available because the consumer caught up versus a persistently growing backlog despite small groups. Only synchronized queue and service measurements can resolve it.

P3, P4, full unit suite and independent host remain open. Historical G3600 FAIL 23/26. All five external lane returns absent from this run. BTRF comparative study inconclusive, missing private delta. No learning or cost gain inferred.
