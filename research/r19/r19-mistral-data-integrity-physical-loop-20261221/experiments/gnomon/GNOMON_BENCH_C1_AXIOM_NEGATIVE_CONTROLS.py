"""AXIOM falsification probes. Run on exact supplied GNOMON_BENCH source via PYTHONPATH.
The runner reports observed negative-control failures; exit 1 if any unsafe outcome remains.
No private data, network, or app/device operations.
"""
import json
from dataclasses import replace
from gnomon.fragment import multi_view_audit
from gnomon.ledger import Ledger
from gnomon.dlv import LimboVault
from gnomon.scrc import CalibItem, Budget, certify
from gnomon.hgcrc import ShiftDetector

def main():
    out = []
    def record(id_, expected, observed, unsafe):
        out.append(dict(id=id_, expected=expected, observed=observed,
                        result="COUNTEREXAMPLE_CONFIRMED" if unsafe else "NEGATIVE_CONTROL_PASSED"))
    def obs(uri):
        return {"value": 42, "EVIDENCE_ANCESTRY_ROOT": {
            "kind": "synthetic", "uri": uri, "content_digest": "a"*64,
            "independence_group": "same-origin"}}
    r=multi_view_audit([obs("fixture:original"), obs("fixture:alias")])
    record("GN-N01", "HOLD: identical content/group cannot prove independence", r, r["gate"] == 1)
    v=LimboVault(Ledger(), ("r1","r2","r3"), quorum=2)
    payload={"op":"set","value":"before"}
    rec=v.submit("k", payload)
    payload["value"]="after"
    v.ack("r1",rec["id"],rec["digest"])
    a=v.ack("r2",rec["id"],rec["digest"])
    # Correct outcomes: reject mutation/no committed state, OR commit immutable original.
    try: value=v.read("k")
    except KeyError: value=None
    record("GN-N02","no commit of unacknowledged mutated payload", {"read":value,"ack_status":a.status},value=="after")
    c=certify([CalibItem(1,1,1)]*100,0.5,Budget(.2,.2,.2),.05)
    forged=replace(c,risk_bound=0.,acc_lcb=1.,util_lcb=1.,status="CERTIFIED")
    obs_=dict(original=c.status, modified_bounds_verification=forged.verify())
    record("GN-N03","untrusted purported certificate must not verify as certified",obs_,c.status=="HOLD" and obs_["modified_bounds_verification"]=="CERTIFIED")
    detector=ShiftDetector()
    detector.fit([CalibItem(1,0,1,"g1"),CalibItem(1,0,1,"g2")])
    r=detector.trigger({})
    record("GN-N04","insufficient/empty deployment window must not return MATCH",{"status":r.status},r.status=="MATCH")
    print(json.dumps({"scope":"SYNTHETIC_PROTOTYPE_ONLY","results":out},indent=2,sort_keys=True))
    return int(any(x["result"]=="COUNTEREXAMPLE_CONFIRMED" for x in out))
if __name__=="__main__":
    raise SystemExit(main())
