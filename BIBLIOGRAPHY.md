# BIBLIOGRAPHY (DIN ISO 690; access verified 2026-12-17/18)

1. HERLIHY, Maurice Philip; WING, Jeannette M. Linearizability: a correctness condition
   for concurrent objects. ACM Transactions on Programming Languages and Systems.
   1990, 12(3), 463–492. DOI 10.1145/78969.78972. — accessed via DOI landing page
   (metadata); used for the sequential-spec/history discipline in SPEC_SEQUENTIAL.md.
2. SQLite Consortium. Transactions and locking (lang_transaction.html); PRAGMA
   (pragma.html); Write-Ahead Logging (wal.html). sqlite.org. — accessed 2026-12-17;
   used for the transaction-state contract and BUSY classification. Version basis of the
   candidate engine: SQLite 3.46.1 (sqlite-jdbc 3.46.1.3); host cross-check engine 3.54.1.
3. GU, Penghui et al. Application-Level Crash-Consistency Testing (Pathfinder).
   Proceedings of the ACM on Programming Languages (OOPSLA 2025). DOI 10.1145/3720431;
   arXiv:2503.01390. — accessed via arXiv abstract 2026-12-17 (abstract-level; no
   performance values transferred); used to justify crash-boundary probe design.
4. GOOGLE. SensorManager / SensorEvent API reference. developer.android.com. — accessed
   2026-12-17 (web reference); used for the asynchronous flush-ACK contract modelling.
5. ORACLE. Java SE: RejectedExecutionHandler / ThreadPoolExecutor API documentation.
   docs.oracle.com. — accessed 2026-12-17; basis for the executor probe (D24/C21).
6. BIPM; IEC; IFCC; ILAC; ISO; IUPAC; IUPAP; OIML. JCGM 102:2011 — Supplement 2 to the
   GUM: Extension to any number of output quantities. bipm.org, DOI 10.59161/JCGM102-2011.
   — accessed via DOI page (metadata); used for the multivariate covariance treatment.
7. NEXUS Ω OMEGA — AXIOM. R52_2_7 Independent scientific final adjudication
   (sealed package ded296cd1ddc1274de671226239f036480e87e749426524b195514010177d83f,
   received 2026-12-17). — intake-verified this turn; inherited contract source.
8. NEXUS Ω OMEGA — AXIOM. R52_2_8 Atomic Integration & Source-Exact Convergence, neutral
   order (issue #523, pinned commit cc6b5497e3136556457ed38aaef93883eadb465e, order ZIP
   sha256 1d7df93a8601f82e36d1b381bc019ea5f13036d46f6102765ef681389aaee2f6). — remote
   retrieved and hash-verified this turn.

Primary vs abstract/preprint: [3] abstract-level only; [6] metadata-level; [1] metadata-
level. All normative engineering behavior was verified EMPIRICALLY on the candidate, not
adopted from literature. No invented references.
