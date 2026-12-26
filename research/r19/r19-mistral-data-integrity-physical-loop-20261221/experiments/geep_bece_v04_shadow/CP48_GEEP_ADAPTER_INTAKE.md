# Ω CP48 adapter intake — AXIOM independent follow-up, 2026-12-26

STATE=85_TESTS_REPRODUCED_WITH_NEW_COUNTEREXAMPLE; C1_DESCRIPTIVE_ONLY
Original source preserved, no production or permit authority.

Operator-supplied CP48_G~1.ZIP CRC PASS, three files, SHA256
9db43dcc8af1f2b7f9ec263dacb59495e6facbe19d0e9f0f66dc32e2f07bd54b.
All three exact hashes match CP48 machine receipt:
- curiosity_fw/fail_closed_adapter.py b60e96aec5fc777e2726ad1e54a3a13609476c163c897bfe1a824781ee7d4494
- curiosity_fw/tests/test_fail_closed_adapter.py e0f7d1a64b0ec0eb24b09d5430613d8912f4fa2318cd18cde3823ab45d9e1396
- CP48_GEEP_RESEARCH_REPORT.md 9a594432e0b1b2baf88510fc8ffb7847eef6400a814ca5aa82d567caa6cce392

AXIOM extracted original v0.4 prototype from operator's archive and added
the two delivered Python files in an isolated copy. Executed:
`python3 -m unittest discover -s curiosity_fw/tests -t .`
85 tests in 0.076s, OK. Not an efficiency measurement. The report contains
private workstation paths; keep its original bytes in operator custody.
Only exact two Python files and this sanitized receipt are published.

New independent behavioral counterexample, on new disposable local ledger:
```python
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
from curiosity_fw.fail_closed_adapter import FailClosedLedger, AdapterError
with TemporaryDirectory() as t:
    p = Path(t) / "ledger.jsonl"
    l = FailClosedLedger(p)
    try:
        with patch.object(l, "_write_tail", side_effect=OSError("injected")):
            l.append("p1", None, .2, "NO_GAIN", "FAIL")
    except AdapterError as e:
        print(e)
    print(p.exists(), l.tail_path.exists(), l.verify_chain())
    print(l.append("p2", None, .2, "NO_GAIN", "FAIL")["probe_id"])
```
Observed:
LEDGER_COMMITTED_TAIL_ANCHOR_FAILED
True False True
p2

Cause: _check_tail returns normally when tail_path is absent, even for
nonempty ledger. First-write anchor failure is not caught by an old-tail
mismatch because there is no previous anchor. The existing suite cannot
establish all first-write/anchor-deletion crash semantics. Fix in new
version only; distinguish truly empty genesis from a nonempty unanchored
ledger. Add targeted first-write failure and missing-tail negative fixtures.
No automatic re-anchor of a nonempty untrusted ledger. A legitimate
recovery must externally reconcile prior evidence and record an explicit
recovery event; preserve source bytes. Also review malformed record
exceptions and actual process-vs-caller asserted identity; do not claim OS
enforcement or authenticated witness. One-read is a local coordination
contract, not global authorization. Missing/invalid memory must not block
otherwise authorized R52 work.

Original source ZIP and R0 narrative already in AXIOM/operator custody
and earlier source manifest. Original pre-reconstruction agent-point
code still not supplied; no further broad filesystem search.
