# Ω R53.4 — CP61 WAKE & START (MISTRAL only)
Parent: 1de8b268e18cec193f656e86bf0d5fb2db0d606c. Read at immutable commit containing this START, not moving branch HEAD.
1. [CP61 adjudication](checkpoints/CP61_R53_3_AND_GNOMON_ADJUDICATION.md) · [sole R53.4 order](checkpoints/61_NEXUS_OMEGA_AXIOM_R53_4_MISTRAL_RUNTIME_CLOSURE_ORDER_20261228_R0.md) · [machine anchor](checkpoints/CP61_R53_4_ORDER_ANCHOR.json) SHA-256 951de272cf5a77b11b7b4a8fbdf053dd6d68aebe1417810bdf9e20057e4b91a1, 4326 bytes. [GNOMON protocol](experiments/gnomon/GNOMON_LIVE_REFERENCE_CONTRACT.md) SHA-256 a5f78ac287a0faf374f8c3f40c91b54f413e36de7733ce64f94b431577a77dca.
2. In research root:
```bash
python experiments/wake_irp_v01_3/wake.py --root . --manifest experiments/wake_irp_v01_3/manifest_cp61.json --expected-sha256 33935c3e82a3a9c432085c7c93b5d35b3e555a744766354546bfea10c340c578 --node MISTRAL
python experiments/learning/validate_order_anchor.py --root . --anchor checkpoints/CP61_R53_4_ORDER_ANCHOR.json --expected-sha256 951de272cf5a77b11b7b4a8fbdf053dd6d68aebe1417810bdf9e20057e4b91a1 --expected-parent 1de8b268e18cec193f656e86bf0d5fb2db0d606c
```
3. Require CONTEXT_REHYDRATED and ORDER_ANCHOR_VALID. No authority/authentication from WAKE or validator. Execute P0–P5 in one order; no extra primary workloads for GNOMON. GNOMON protocol is separately pinned in index and anchor return_contract. Original three lanes retained. No private held-out access for Mistral; no self-score, no provider-limit bypass.
4. C1_DESCRIPTIVE_ONLY. No physical/live app, release, merge, production source push, calibration adoption; Cursor final integrator. 
