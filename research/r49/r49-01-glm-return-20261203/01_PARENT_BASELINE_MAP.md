# R49-01 · 01 Exact Parent and R48 Baseline / Gate Map

## Canonical parent chain (locator + hash, no recursive embedding)

- Parent foundation: R49-F-0001/r00 — Issue #73 (NEXUS-OMEGA-PRIVATE-SCIENCE-CUSTODY),
  parent commit `acf8f6d2d191d079783b0dbff41ea798b53343b7`, decoded parent ZIP
  14,474 B, SHA-256 `7e695a649dbff3da3135426cd2f382bd55fffce98f1b5dc87338f2a859c459f0`,
  verified by AXIOM from decoded remote bytes (operator-side REMOTE_REHASH=MATCH).
- This round: R49-01-O-0001/r00 — Issue #74, pinned commit `3bbc0bfff1fc78fbc25d0f3a85ecdfc16e4f94f5`,
  canonical order ZIP 29,294 B, SHA-256 `7e925e1850b2fae5fb3f8b5ee9cc6abd4096b223a51201833c85bb4b51a08420` (sidecar read verbatim
  by expert; see 11 for the typed transport gap on local byte verification).
- Nine-round R49 roadmap unchanged (R49-R1 .. R49-R9); R49-02 start = NO.

## R48 baseline map (G00–G11), no relabeling of partials as PASS

- Original G00–G11 contract: `1068a02b0cc25a0d61132e8d5820054e0d3b9f46`.
- Latest R48 return: `57d6ff8fc09a675a5817e7aeb5d98ed509ac4e2a`, 7,247 B,
  SHA-256 `aa5cab31b2540ca9525df0098c6f7007e47cfa9cb473a3ad4fdec44b81bcef11`.
- R0 differing sealed identities retained; old 6,200-byte receipt vs current
  7,247-byte seal distinction kept; supplemental evidence 213,066 B SHA-256
  `1b80689cc1634d36489e4038be6967c546d0f70f2c1b92949578a71e2785aad3`
  local-only prior receipt; PR507 transport discrepancy remains OPEN (no fresh
  evidence this round; no walk data received; no new campaign assumed).
- Cursor-reported device state: CPH2219, Android 13, vc19 com.nexusomega.maps,
  13/13 unit, install and partial launch/UI; reported APK 23,012,236 B
  `bd72ec30c656ca9006bc7f85827f536938bdfe1e13d9561a59a4066d2d671091`.
  source/APK/raw tests/UI NOT independently available to the expert (SOURCE_GAP).
- G10 original transport criterion NOT replaced by installed-version identity.
- PHYSICAL_Q_R = NOT_ESTABLISHED · SMT = 0/4 · BODYTWIN_VALIDATED = NO.
- R48 Issue #72 original implementation mandate stays ACTIVE and incomplete;
  R49-01 adds scientific foundation research only; no new Cursor order, no
  R48-10.

## Gate map deltas produced by this round

| Gate | Status after R49-01 | Exact object | Next action |
| --- | --- | --- | --- |
| G00–G11 | UNCHANGED (all partials remain partial) | as above | R48 order remains owner |
| NCAG V0.1 | RESEARCH_CANDIDATE (synthetic receipts) | 07 receipts | R49-02 disturbance adjudication |
| Stability envelope | ACCEPT_WITH_CAVEATS candidate | 04 + 07 | magnitude/correlation sweeps in R49-02 |
| Rollback golden | NOT_RUN_PHYSICAL | 08 | disposable clone only; device path stays with R48 order |
| Canonical order ZIP byte check | SOURCE_GAP (expert lane) | 11 | operator rehash already MATCH; expert typed gap documented |
