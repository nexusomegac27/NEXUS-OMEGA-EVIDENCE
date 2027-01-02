# Ω R53.5 — CP62 WAKE & START (MISTRAL only)
Parent 7fdad35fbe9577ba76c2cc204593cd4ab8265259. Read at immutable commit containing this START, not moving branch HEAD.
1. [CP62 adjudication](checkpoints/CP62_R53_4_ADJUDICATION_AND_CUSTODY.md) · [sole R53.5 order](checkpoints/62_NEXUS_OMEGA_AXIOM_R53_5_MISTRAL_HOST_QUALIFICATION_ORDER_20261228_R0.md) · [machine anchor](checkpoints/CP62_R53_5_ORDER_ANCHOR.json) SHA256 17f72322ab7aaabc2b0d4f3c548f6648f6aa49f400dcb2ac988b64a0fd9a5378 · [GNOMON custody design](experiments/gnomon/NEXUS_OMEGA_SECRETS_CUSTODY_LEARNING_V1.json) SHA256 1c66066733f2feb314a4e8e3731b4461f09ee416d9f61280cbb24ecad878b3e5 · [public CP61 observation](experiments/gnomon/CP61_PUBLIC_OBSERVATION.json).
2. In research root:
```bash
python experiments/wake_irp_v01_3/wake.py --root . --manifest experiments/wake_irp_v01_3/manifest_cp62.json --expected-sha256 b3476867e171cf7eb10a21487b11f143bb4b4859c5338ab94158ace40a23ffe3 --node MISTRAL
python experiments/learning/validate_order_anchor.py --root . --anchor checkpoints/CP62_R53_5_ORDER_ANCHOR.json --expected-sha256 17f72322ab7aaabc2b0d4f3c548f6648f6aa49f400dcb2ac988b64a0fd9a5378 --expected-parent 7fdad35fbe9577ba76c2cc204593cd4ab8265259
```
3. Require CONTEXT_REHYDRATED, ORDER_ANCHOR_VALID and exact refs. Authority not from validator. Execute P0–P5 in one order. New runtime only on a proven independent disposable host; if not present preserve exact partial. No private vault/gold access, production server writes, physical/live app, release, merge, or source push. Cursor final integrator. GEEP/ANAGNORISIS/KAIROS remain subordinated.
