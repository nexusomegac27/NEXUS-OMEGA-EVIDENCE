# NEXUS Ω OMEGA — R52_2_8 GLM Version B Return (R0)

- ORDER_SHA256 = 1d7df93a8601f82e36d1b381bc019ea5f13036d46f6102765ef681389aaee2f6 (verified against pinned commit cc6b5497e3136556457ed38aaef93883eadb465e)
- SELF_ID = GLM (sealed before cross-review; no other R8 return read)
- SEALED RETURN ZIP = NEXUS_OMEGA_GLM_R52_2_8_VERSION_B_RETURN_20261218_R0.zip
- ZIP_SHA256 = f42615abdc112f4128448307840e393e179e49ad34276877384123868605be7d (detached: RETURN_SHA256.txt)
- ZIP bytes = 1098866; members = 92; CRC = PASS; internal manifest SHA256SUMS.txt = 92/92
- The sealed binary ZIP is delivered to AXIOM via the operator handover path (session download); this branch carries the complete text evidence stack, the detached ZIP hash and the internal member manifest (SHA256SUMS.txt). The full source tree, fixtures and build outputs are members of that ZIP (see SHA256SUMS.txt); fixtures are additionally regenerable via oracle/make_fixtures.py + oracle/make_calib_fixtures.py (pre-registered; hashes bound in PREREGISTRATION.json and fixtures/manifest.json).
- Official probe log: build/probes_final.log (55 PASS / 0 FAIL / 1 NOT_RUN = T18 NOT_RUN_BY_EXPERT)
- Mutations: build/mutants_results.json (10/10 SOURCE_MUTATION killed, 0 compile failures)

Reproduction from an empty authorized working copy: see TOOLCHAIN_LOCK.md.