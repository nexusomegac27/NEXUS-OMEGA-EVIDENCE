# Ω CP50 — R6 closure and R7 foundation
2026-12-26 | AXIOM | C1_DESCRIPTIVE_ONLY

## Main research
R6=CLOSED_PARTIAL_WITH_EXACT_ACTION, not G600/G3600 closure. Parent GitHub
d6d914c0cb803db421ef99c6cffdb16f24576055; 34 rows, old 33-row prefix matches
d44703b963c665ddd31030dbd2f1f215631f9332. Independent scope: archive CRC,
12/12 outer manifest entries, nested private and sanitized ZIP CRC,
review of patch and reports; no Android raw runtime rerun/independent
raw rows. CP49 operator outer ZIP SHA256
2e298aa4719abdc77b3d0e29e719ec936a06ebf9113d1ef720a2fd08bd2a0d62.
Sanitized 10480 B b6d71e6886ff789a4234b3d5ff6a032088cdeecd28c08d05ee58cb8f4ec62a86;
private 24434 B 4265f0416f80d0bf4fd1e57b0a30e6ee121cc0251c03e478b4a2c0679add9801.
CP49 diagnostic patch 2104de3a19fd141be60e63767448cd4c717722d9327d7dbe2ee7367e71c5493b
base f9d2735b7f0a81a9a8e4eef6c6efd9e1b6519188; no committed candidate or VC62.
CP49 diagnostic APK 8898628c8d80ae44af3733b0702f303fe8444c924ffae67914fa84cf13ad714c
test APK 327e87bb9c825c79b5a96e76c58c42b49cb27d667c45df8933709326549617af;
not final VC61 APK 93608cafa390981e3b5d78f4f171316bacbceedb738727ab338ba1b5315226c3.
Final VC61 G600 NOT_RUN. CP47 G3600 FAIL with 111007 DB/JOURNAL vs
108959 segment rows; 2048 DB-only, RECOVERY_PENDING, no SEAL_OK.

Reported CP49 copied 119998-row fixture first rotation at 100Hz per stream,
12000 callbacks per injection:
| Condition | Stop | Runtime seconds | Max pending | Max wait ms | Writer lag ms |
|---|---|---:|---:|---:|---:|
| CP48 baseline trace | clean | 79.167 | 2344 | 8199 | 1128 |
| CP48 baseline no trace | clean | 99.358 | 2332 | 8099 | 3362 |
| CP49 aggregate trace | clean | 100.450 | 1160 | 7840 | 1013 |
| CP49 aggregate no trace | timeout | 114.983 | 2739 | 65431 | 896 |
| CP48 fresh repeat no trace | timeout | 117.159 | 2113 | 8868 | 397 |

Three clean out of five, not independent efficacy trials or a gate.
The aggregation patch changes repeated disposition attempts and counting;
the evidence does not establish a causal treatment effect. CP48 pre-STOP
pending-zero oracle invalid in presence of 3s reorder hold; terminal
conservation remains mandatory. CP49 runner errors: filter syntax,
clock-domain offset, actual rotation misaligned, 45s host timeout for
60s injection. Preserve as negative experience; do not repeat or count
as genuine candidate failure. First blocking operation and environmental
contribution not established. R7 authorized discriminating next action
in CP50 order. Physical activation still Cursor.

## GLM — CHRONO_IDENTITY_ANCHOR v0.1
Original operator ZIP 92724 B, SHA256
821d6675a376af0d45f8058ad892a8da05401c4f610d27144e0787bcd2c40359.
Independently CRC PASS, reran 108/108 unittest and measured M1-M10 reproduction
on synthetic fixtures; CP48 bundled subset 8/8 (not full previous suite).
Determined ledger hash ee5d625faca7cbcefc1666b3a82fcd6c477449ae743648e71ee7f7ffcf1ce25d.
Positive: explicit work period, strict replay, open-anchor stale detection,
deadline transition, observable deterministic tests, no model/network
calls in measured scenario. No proof of live field quality or security.
Independent disposable cases:
1. Inject failure on first _write_tail after append. Nonempty ledger has
   no tail; verify_chain returned True and later append was accepted.
2. Construct two AnchorRegistry instances on same open anchor. Resolve
   in A then stale B; both ANCHOR_RESOLVED were appended, later replay
   raises REGISTRY_HISTORY_INVALID. Not an atomic cross-instance transition.
3. Restart ChronoStack.from_yaml with existing active ledger and new clock;
   next orientation query appends new GENESIS clock predecessor while
   ledger verification returns True. Separate chains need joint binding.
4. SystemTimeSource.uncertainty_ms returns zero without time calibration.
   Unknown is not measured zero. Monotonic elapsed deltas require
   compatible clock epochs; never concatenate reboots as UTC truth.
GLM acknowledges restart gap; not an accusation of concealed evidence.
Synthetic key is intentionally public; HMAC and SHA integrity alone are
not independent timestamp or authenticated agent identity. v0.2 remediation
specified in order. IRP read-only v0.1 does not depend on GLM ledger.
Source provided as isolated prototype files, never connected to production.

## GEEP live learning
CP49 G0 fork independently reran 89 tests OK with copied CP48 baseline;
missing-tail guard and explicit recovery positive. No prospective
G1-G3 evidence or measured efficiency benefit. Maintain existing
experience compass, no historical rewrites. Subordinate statistical
compass: per task type and candidate/dependence unit, report correct
reference retrieval/mandatory constraint recall, false-ready/false-hold
counts, invalid or repeated actions, active/wall seconds, observable
tool calls and cost, outcome/receipt; null when unknown. Separate
safety from utility. Compare predeclared similar episodes using paired
differences when possible; use confidence intervals only if appropriate,
do not generalize five dependent trials. If forecasting probability p
for a binary verified outcome y, record Brier (p-y)^2 and sample count;
no single agent rank, no inference of consciousness or persistent self.
Use outcome feedback and explicitly revisable selection policies.
Negative evidence is retained and can be superseded, not erased.
User research material (design, not empirical proof): IRP sketch TXT
3b2f354d1dc1437a17fa9da33fdf477184629004fe4c0a64ebf9abc3917a6581;
chrono order TXT 3f2ca639196fb6cae96a518ae361968cc4f883bfc9c9b352f757fa7d543b7b93;
GEEP compass TXT 5521e8c8567d3d5e29e1ff275f61c3a7788b0639d6ebc6ce5536cf39a06ef3e0;
metacognition PDF 54804b8d257e92cf8b1c31bc5dc84573c8722b0915b765263cd4c15c023f4ba3.
Python monotonic clock reference: https://docs.python.org/3/library/time.html#time.monotonic
GLM literature claims not all independently confirmed; use verified source
behavior rather than unverified publication names or draft as normative standard.

## Identity
Operational working identity = named project role + bounded active order +
evidence and authority context, not persistent consciousness or same process.
The new WAKE reads an externally pinned digest and reconstructs a small role
packet without executing instructions from a ledger. Read-only, no provider
hook yet, no privilege escalation or identity authentication asserted.
Separate manifest verification from authenticated checkout/order provenance and
actual capability/authorization checks. No autonomous activity assumed.
