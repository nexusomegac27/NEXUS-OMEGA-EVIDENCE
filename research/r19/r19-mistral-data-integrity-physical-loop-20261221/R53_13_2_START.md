# Ω CP88 / R53.13.2 — MISTRAL START

Execute this checkpoint only at its immutable order commit (supplied in AXIOM's handoff). Evidence parent: 89b03735a3a1ead053448fb1d2e3fbc7d6ea99c3. Work from the directory containing this START.

- [Full CP88 primary order](checkpoints/88_NEXUS_OMEGA_AXIOM_R53_13_2_MISTRAL_OVERNIGHT_ADMISSION_AND_OPPO_QUALIFICATION_ORDER.md)
- [CP88 anchor](checkpoints/CP88_R53_13_2_ORDER_ANCHOR.json)
- [WAKE manifest](experiments/wake_irp_v01_3/manifest_cp88.json)
- [CP87 adjudication](checkpoints/CP87_R53_13_1_2_AXIOM_RETURN_ADJUDICATION.md)
- [AXIOM counterprobe results](checkpoints/CP87_AXIOM_MODEL_COUNTERPROBES.json) and [runner](checkpoints/CP87_AXIOM_MODEL_COUNTERPROBES.py)

Order SHA256: c7c64a00f96420e51a8e8fb731cb18012b312480b5f206109f7a247c4a7d9138  
Anchor SHA256: ff88b3d610ab93e8096e29e5fad44ef3855269b2f1c4c49d4959147f07c158d3  
WAKE manifest SHA256: a00ac83cb054c652c0520ee9449f40d1bdb110445a2c39e59e7d04239e33a306

Run, once, at the pinned checkout:

~~~sh
python experiments/learning/validate_order_six_lanes.py --root . --anchor checkpoints/CP88_R53_13_2_ORDER_ANCHOR.json --expected-sha256 ff88b3d610ab93e8096e29e5fad44ef3855269b2f1c4c49d4959147f07c158d3 --expected-parent 89b03735a3a1ead053448fb1d2e3fbc7d6ea99c3 --manifest experiments/wake_irp_v01_3/manifest_cp88.json --manifest-sha256 a00ac83cb054c652c0520ee9449f40d1bdb110445a2c39e59e7d04239e33a306
~~~

Expected: ORDER_ANCHOR_VALID_SIX_LANES, CONTEXT_REHYDRATED, 13 additional refs, 99 index rows, prefix MATCH, 26/26 gate names, authority NONE_FROM_VALIDATOR. Existing lane modes are historical metadata: no independent subresearch, no other agent dispatch, no Cursor. Mistral starts local source work immediately; conditional physical scope as in §1. One overnight pass; no unchanged retry; no production release. The evidence branch update is not physical authority.
