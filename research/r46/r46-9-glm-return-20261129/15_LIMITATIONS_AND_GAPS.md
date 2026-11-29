# Limitations & Outstanding Gaps — R46-9 GLM-R1

OBJECT=NEXUS_OMEGA_R46_9_GLM_R1_LIMITATIONS_20261129_R0

1. Kotlin/JVM absent -> M05 Kotlin golden-bytes cross-check NOT_RUN (production APP acceptance gate).
2. PFV private repo paths inaccessible -> SOURCE_GAP in M01/M08 rows; not invented.
3. CVE-2026-116630 primary record unreachable (NVD JS-empty; MITRE converter error) -> index-level quarantine.
4. Nature d41586-026-00965-3 fetch timeout -> index-level only; 1 transient retry NOT re-attempted after route switch already consumed.
5. RFC 8785 UTF-16 ordering caveat (S6) is community-sourced; verified against RFC text only at clause-recall level -> verify primary before freezing M05 contract text.
6. Crash evidence limited to SIGKILL of own children; no authenticated observer, no power-loss simulation.
7. Hardened reference is local-loopback only: no TLS, no multi-tenant auth server, no distributed consensus; exactly-once NOT claimed.
8. Communication-efficiency metrics remain DESIGNED, unmeasured (no agent-pair experiment in lane).
9. All physical lines NOT_RUN by governance: no capture, no install, no WWW write; BODYTWIN_VALIDATED=NO unchanged.
10. Historical gates unchanged: physical14=0/14, canonical_negative=0/24, quorum=0/3, full_science=0/10, ALT_D ACTIVE, E23 HOLD, W1/B01-B05 OPEN.
11. Local seal carries no external timestamp (disclosed in 00).
12. Model identity is self-reported (GLM-5.3-Flash/Z.ai); no authenticated identity claim; version string UNKNOWN.
