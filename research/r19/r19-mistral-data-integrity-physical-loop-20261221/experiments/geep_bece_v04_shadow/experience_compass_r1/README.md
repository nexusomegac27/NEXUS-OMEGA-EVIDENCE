# Ω GEEP v0.4 — EXPERIENCE COMPASS R1 (2026-12-26)

**State:** experimental, replay-only, C1_DESCRIPTIVE_ONLY. A subordinate research
branch, not an Android integration, agent security boundary, release gate,
autonomous action authority or model-training service.

## Goal

Convert independently attributable experiences (including failed probes,
falsifications, invalid oracles, and wasted probes) into compact, persistent
orientation at the node and Nexus levels. Retain the successful controls too.
A failed hypothesis/test is not automatically a failed investigation. A gate
PASS is not automatically new knowledge.

| Signal | Archive | Statistical treatment |
|---|---|---|
| GAIN | A predeclared independent oracle resolves the target uncertainty, including falsification | Gain |
| NO_GAIN | Valid executed probe gives no qualifying new answer | No gain |
| INVALID_ORACLE | Defective test, contaminated fixture, unsuitable criterion | Count separately; cost remains |
| ABORTED / INCONCLUSIVE | Interrupted execution or unresolved question | Count separately; cost remains |
| RETROSPECTIVE / REPORTED | Prior reports and lessons | Memory only; no prospective calibration |
| SYNTHETIC | Controlled fixtures | Separate synthetic statistics; no physical claims |

The field summary estimates the **observed rate of useful outcomes** under
one exact protocol/context, candidate identity and strategy. It gives the
Beta(1,1)-smoothed descriptive estimate (g+1)/(g+n+2), the model's standard
deviation (conditional on its assumptions), counts for every outcome, and
gains per measured wall-clock minute including invalid/inconclusive trial costs.
It is not the probability that a hypothesis is true. Do not rank unknown costs
as zero; do not infer independence from a hash. Local and matched global views
are side by side, not blended. Global aggregation is across nodes only under
the same context and candidate; no automatic pooling across technology,
device, protocol, evidence class or software revision. The catalog retains
all contexts for manual transfer of lessons. Exploratory candidates not yet
tried are unknown, not rejected. A new Node uses existing memory, not a new
identity for the same dependence unit.

## One contract, one deterministic return loop

1. Before execution, append a sanitized PLAN to `EXPERIENCE.jsonl`; use an
   independently attributable episode/unit ID, fixed research context (including
   protocol and oracle version), exact candidate hash or unambiguous immutable
   identity, strategy, question, falsifier and oracle. Commit the plan **before**
   running; retrospective plans cannot be made prospective by relabeling.
2. Execute via the existing assigned research order, outside this module.
   Use bounded instrumentation rather than repeated agent polling.
3. At actual terminal return, append a REVIEW bound to the canonical JSON
   SHA256 of the PLAN, with evidence reference and per-episode receipt hash,
   independent reviewer, result/outcome, actual elapsed wall milliseconds or
   null, transferable lesson and next discriminating probe.
4. Use REPORTED until an independent reviewer has verified the evidence and
   outcome. Reserve ADJUDICATED for that externally verified state. Reviewer
   names are NOT authenticated by this module; the commit history and custody
   are the external source of truth. No edits to prior event bytes. Duplicate
   episodes, dependence units and receipt hashes are rejected. Corrections must
   be adjudicated externally and recorded as a separately versioned view with
   an explicit link to the original; no correction/supersession event type
   exists yet. Do not silently drop negative outcomes.
5. Produce the deterministic local and global summaries after each return.
   Consume the advisory cost ranking as a research hint, never a permission.
   A missing/corrupt ledger does not stop R52; report GEEP unavailable and
   preserve the app's original governance. Only public-safe summaries and
   receipt hashes belong here. No raw sensor measurements, DB, secrets, logs,
   private paths or device IDs.

```sh
python3 -m unittest -v
python3 refresh.py EXPERIENCE.jsonl
# If extending an existing ledger:
python3 refresh.py EXPERIENCE.jsonl --previous previous_experience.jsonl
python3 experience_compass.py EXPERIENCE.jsonl --context r52-queue-diagnostic-v1 --candidate CP48-diagnostic-family-not-exact-binary --node MISTRAL
```

All computation uses Python standard library. The committed historical seed
contains four CP48 diagnostic reports. Each evidence hash binds a canonical
projection of the supplied CP48 machine receipt, not the underlying raw
instrumentation report; all records are RETROSPECTIVE / REPORTED and do not
train the prospective score. Source outer ZIP SHA256
3a7a95e22b6a4493a76cdc28f654a535f99ac8588d41d7bb365a42df16420480.
The source diagnostic family is deliberately **not** called an exact VC61
binary. Historical costs are null: JUnit elapsed time alone is not the total
research cost. `make_seed.py` reproduces this transcription from the operator's
private ZIP, never writes the archive. `CP48_EXPERIENCE_VIEW.json` is a static
seed snapshot; refresh computes the current state from the canonical ledger.
A deterministic unit test demonstrates that a valid no-gain trial changes the
smoothed rate from 2/3 (one gain) to 1/2 (gain + no-gain). Another checks that
an invalid oracle counts as its own class, not a negative hypothesis.

## Scientific translation, not wholesale RL adoption

- Ecoffet et al., *First return, then explore*, Nature 590 (2021),
  https://doi.org/10.1038/s41586-020-03157-9: recover a verified research
  anchor, then take a discriminating next step. Do not copy game environments.
- Mavor-Parker et al., *How to Stay Curious while avoiding Noisy TVs using
  Aleatoric Uncertainty Estimation*, ICML 2022,
  https://proceedings.mlr.press/v162/mavor-parker22a.html: separate irreducible
  noise from learnable uncertainty. Uncertain classification remains unknown.
- Andrychowicz et al., *Hindsight Experience Replay*, NeurIPS 2017,
  https://proceedings.neurips.cc/paper/2017/hash/453fadbd8a1a3af50a9df4df899537b5-Abstract.html:
  learn from failed trajectories under alternate goals. For GEEP, relabel the
  *lesson* but preserve original declared target/terminal result.
- *Beyond Noisy-TVs: Noise-Robust Exploration Via Learning Progress Monitoring*,
  https://arxiv.org/abs/2509.25438 (preprint): value progress instead of surprise.
  Neither this nor RND proves noise immunity for our task. RND acts on
  observations and a fixed target does not by itself make random observations
  learnable. See Burda et al., https://arxiv.org/abs/1810.12894.

Operator's PATCHWORK PDF (SHA256
e1610cbb66e72f80777068de8568a2e4ad164dbb45436d24cc3074d6db483044) and
research transcript (SHA256
901784d9e79981d5549b6f57075bf85c6e00c784000bd8b70c6528b494b051d4) provide
a useful fragment and pathology inventory, not verified claims of license,
performance or GEEP integration. Some reference descriptions are inconsistent
(e.g. Go-Explore is not GowU; RND is not per se immune to noisy observations).
No third-party source or assets copied; check specific paper and repository
license before adopting any implementation. An entropy floor is not a
universal safety or learning theorem. Don't map simulated task-policy entropy
to actual LLM internals when those logits are unavailable.

## Next bounded study — actual efficiency, not number of tests

Start with prospective matched shadow probes in existing orders, no new
long-running app tests for GEEP. Define a fixed context/criterion and budget,
record both the baseline planned next probe and the advisory alternative
before outcome, and compare on matched synthetic/held-out tasks. Use distinct
episode units and independently authored oracle. Primary: qualifying gains per
total elapsed minute, including valid no-gain, invalid, aborted and repeated
probes. Secondary: repetitions of previously falsified actions without changed
conditions, known unknowns resolved, calibration error when enough prospective
valid trials exist, and 0 authority escalation. For later real-world
observation, distinguish selected actions from unobserved counterfactuals;
no claim of causal savings from unmatched logs. Compare fixed baseline,
memory-only, and learning+memory (same budget). Record misses and novel
opportunities as well as efficiency. Keep an explicit bounded exploration
lane rather than perpetually following the historical top scorer. Thresholds
and sample sizes for inferential claims require preregistration before such a
study. These are research targets, not production release gates.

## Remaining work

CP48 reports 85 adapter tests, 8 focused negatives; the exact adapter module,
test, and report bytes are absent from the returned ZIP. Request these 3
small files, bind against the existing SHA256, independently rerun. Original
GEEP v0.4 and narrative are already identified in the prior AXIOM integration
document; no new giant transfer or repeated discovery. The v0.4 original and
its agent-point implementation were not replaced by this separate extension.
The ledger infrastructure remains externally governed: filesystem atomicity,
concurrent writer arbitration, identity authentication, semantic oracle truth,
actual efficiency and production integration are not established.

## Event-triggered refresh

The separate workflow `.github/workflows/nexus-geep-experience-refresh.yml`
is intended to run only on a push affecting this research directory or its
workflow definition on the existing evidence branch. It uses read-only repo
permissions, no model API, no ADB, no cron and no publishing or merge. It
compares the prior published ledger byte-prefix, requires prospective plans
to exist in the previous push before review, runs the small unit suite and
prints the updated catalog. A failed check is a GEEP data-integrity finding,
not an app gate. Workflow execution depends on the repository's Actions
settings and is not inferred from workflow existence. Local fallback is the
same refresh command above.
