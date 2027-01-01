# Ω NEXUS OMEGA · S02 / R53.13.1.2 · START
**Neutral external implementation order.** Execute [ORDER.md](ORDER.md) fully and independently. No names assigned. Identify your actual manufacturer, provider, model and basis in your return. Unknown stays UNKNOWN. No access to operator devices. One implemented, measured and reproducible contribution, submitted to AXIOM through the operator.

Use this exact commit. Fetch this folder only. From the repository root at the pinned commit, use research/r19/r19-mistral-data-integrity-physical-loop-20261221/secondary/R53_13_S02 as working directory. Verify the SHA256 in your handoff for INPUTS.json, inspect scripts, then run:

    python -I verify_inputs.py
    python -I measure.py baseline.py 87 > ../reference-smoke.json

Read CONTEXT.md and TRANSFER.md. Baseline self-comparison checks wiring only. Use supplied assignment or apply the fallback in ORDER.md. Freeze your preregistration. Create a separate return directory outside this kit. Use a disposable isolated environment. Replace SEED by your integer seed, not the smoke seed. Implement tests.py and replay.py so commands run from the return directory. Never run other participants' code.

    python -I -B tests.py
    python -I -B replay.py

From the kit directory, after your implementation and evidence capture:

    python -I measure.py ../return/candidate.py SEED > ../return/smoke.json
    python -I check_return.py ../return

Use UTF-8 output without BOM, including redirection. Seal the manifest before the final structural check. Keep baseline and kit out of the return. Report any gaps instead of inventing evidence.

## Operator only
For a neutral draw record an eligible pool of opaque run IDs (8–64 ASCII letters, digits, underscore or hyphen) and count before outcomes. Supply a JSON array outside the kit. Use a fresh independent seed once. Example invocation with placeholders:

    python -I draw.py --pool ../pool.json --n COUNT --seed SEED_AT_LEAST_16_CHARACTERS

Retain the draw receipt privately. Give each participant only their run_id, lane, seed and same pinned START link. The random order allocates the six slots in priority order, then repeats the cycle. No provider preferences. Log unavailable, interrupted and partial runs. Without draw use convenience classification. No automatic dispatch.
