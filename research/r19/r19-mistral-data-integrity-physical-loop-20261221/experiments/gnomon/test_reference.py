"""Public negative controls. Requires the hash-pinned CP60 sanitized return."""
import copy, hashlib, json, sys
from pathlib import Path
from evaluate_return import evaluate,load_return
raw=Path(sys.argv[1]).read_bytes()
pin=json.loads(Path(sys.argv[2]).read_bytes())
data,n=load_return(raw,pin["return_sha256"])
assert n==17 and evaluate(data,pin)["qualification"]=="NOT_ESTABLISHED"
cases=[
("promotion",lambda x:x["machine_receipt.json"].update(gate_qualified=True)),
("relax_budget",lambda x:x["qualification.json"].update(hard_gate_deadline_to_seal_ok_ms=999999)),
("invent_timing",lambda x:x["qualification.json"].update(current_full_route_native_ms=1)),
("drop_gate",lambda x:x["gate_table.json"]["checks"].pop()),
("claim_physical",lambda x:x["machine_receipt.json"].update(physical="YES")),
("fake_test_total",lambda x:x["diagnostic_measurements.json"]["full_host_tests"]["totals"].update(tests=999)),
("wrong_anchor",lambda x:x["order_anchor_records.json"]["START"].update(order_anchor_sha256="0"*64)),
("fabricate_learning",lambda x:x["subresearch.json"]["GEEP"].update(metrics={"saving":99})),
("erase_failure",lambda x:x["diagnostic_measurements.json"]["full_host_tests"].update(failure_cases=[])),
]
refused=[]
for label,mut in cases:
    p=copy.deepcopy(data);mut(p)
    try:evaluate(p,pin)
    except ValueError:refused.append(label)
    else:raise AssertionError(label)
try:load_return(raw+b"X",pin["return_sha256"])
except ValueError:refused.append("tamper_zip")
else:raise AssertionError("tamper_zip")
print(json.dumps({"public_negative_controls_refused":len(refused),"total":len(cases)+1,"cases":refused,"scope":"PUBLIC_REGRESSION_MUTANTS_NOT_BLIND_AGENT_TESTS"},indent=2))
