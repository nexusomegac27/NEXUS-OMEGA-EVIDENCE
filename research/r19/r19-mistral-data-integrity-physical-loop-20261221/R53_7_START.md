# Ω CP64 / R53.7 — sole MISTRAL execution entry
Read at immutable commit containing this START, not moving branch HEAD. Immediate evidence parent 4dc8f5a2d71f0e21c3e9469b53729af95ce06371.
[Execution order](checkpoints/64_NEXUS_OMEGA_AXIOM_R53_7_MISTRAL_RUNTIME_CLOSURE_ORDER_20261229_R0.md) · [CP64 foundation](checkpoints/CP64_R53_6_ADJUDICATION_AND_RUNTIME_HANDOFF.md) · [four-lane map](experiments/learning/CP64_FOUR_LANE_EXECUTION_MAP.json) · [order anchor](checkpoints/CP64_R53_7_ORDER_ANCHOR.json) · [previous synthetic infrastructure receipt](checkpoints/CP63_R53_6_INFRASTRUCTURE_SYNTHETIC_RESULT.md).
In research root (all references pinned, verify before acting):
```bash
python experiments/wake_irp_v01_3/wake.py --root . --manifest experiments/wake_irp_v01_3/manifest_cp64.json --expected-sha256 a943548955f9e99e9a20adce0044de3631cb412f404fe6af03e27ad5ad9e2c4d --node MISTRAL
python experiments/learning/validate_order_anchor.py --root . --anchor checkpoints/CP64_R53_7_ORDER_ANCHOR.json --expected-sha256 a6b7080f3da1c7902fc494f2f0d386956e28454ce1b0938594165447f495235e --expected-parent 4dc8f5a2d71f0e21c3e9469b53729af95ce06371
python -c "import json,hashlib,pathlib,sys; a=json.loads(pathlib.Path('checkpoints/CP64_R53_7_ORDER_ANCHOR.json').read_bytes()); refs=a['oracle']['additional_refs']; ok=all(len((b:=pathlib.Path(v['path']).read_bytes()))==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'] for v in refs.values()); print('ADDITIONAL_REFS',len(refs),'MATCH' if ok else 'MISMATCH'); sys.exit(0 if ok else 1)"
```
Read entire order including permissions/limits. Execute P0→P6 without extra approvals within bounded isolated scope. Public synthetic boot PASS; private workload and current app gates NOT_RUN. Do not copy private data to public repo/runner. If resource absent, exact partial, not more source-only iterations. No physical or live app; Cursor final integrator. Return once with all four subordinate dispositions.
