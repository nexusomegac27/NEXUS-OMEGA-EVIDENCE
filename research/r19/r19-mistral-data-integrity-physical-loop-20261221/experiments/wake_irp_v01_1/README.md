# Ω WAKE NEXUS / CP51 — portability revision v01_1
Run from pinned research directory:
```bash
python experiments/wake_irp_v01_1/wake.py --root . --manifest experiments/wake_irp_v01_1/manifest_cp51.json --expected-sha256 6979213385a2b043cc05635288786d078db4281bd0b9893ce3d1880fb3e4fbc9 --node MISTRAL
```
Original wake engine byte-identical; test-only portability improvement:
WinError 1314 on real symlink creation means SKIP (not PASS); mock path
refusal independently tested. Linux 14/14 including real symlink; no Windows
rerun by AXIOM. No permission elevation. Compare actual fresh-account
startup, not synthetic proof of field effectiveness. Read order and recheck
actual capabilities/authority. No authorization from wake. Pin is externally
supplied, never trust an updated manifest solely because it hashes itself.
