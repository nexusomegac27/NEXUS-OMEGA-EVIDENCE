"""AXIOM synthetic negative probes on exact GNOMON R1. Not physical truth or GOLD."""
from dataclasses import replace
import json
from gnomon.fragment import multi_view_audit
from gnomon.scrc import CalibItem, Budget, certify, certify_grid, hoeffding_radius
from gnomon.hgcrc import ShiftDetector, group_certificate

def run():
    out=[]
    def record(id_, expected, obs, unsafe):
        out.append(dict(id=id_,expected=expected,observed=obs,counterexample=bool(unsafe)))
    a=multi_view_audit([{"value":7,"EVIDENCE_ANCESTRY_ROOT":{"root_id":"asserted-a"}},{"value":7,"EVIDENCE_ANCESTRY_ROOT":{"root_id":"asserted-b"}}])
    record("GN-R1-N01","incomplete, self-asserted roots cannot corroborate",a,a["gate"]==1)
    pop=[CalibItem(1,0,1,"good")]*500+[CalibItem(1,1,1,"bad")]*500
    group=group_certificate(pop,.5,Budget(.2,.3,.3),.05)
    altered=replace(group,groups={"good":group.groups["good"]},status="CERTIFIED")
    obs={"original":group.verify(),"after_removing_bad":altered.verify()}
    record("GN-R1-N02","cannot certify a declared group universe after deleting a failing group",obs,obs["original"]=="HOLD" and obs["after_removing_bad"]=="CERTIFIED")
    detector=ShiftDetector()
    detector.fit([CalibItem(1,0,1,"A")]*40+[CalibItem(1,0,1,g) for g in "BCDEFG" for _ in range(10)])
    counts={g:20 for g in "BCDEFG"}
    obs=detector.assess(counts); obs["missing_group_calibration_share"]=.4
    record("GN-R1-N03","assess absent expected group A; disappearance beyond detection radius not nominal",obs,not obs["shifted"])
    c=certify([CalibItem(1,0,1)]*500,.5,Budget(.2,.3,.3),.05)
    forged=replace(c,risk_est=float("nan"))
    record("GN-R1-N04","nonfinite statistic is invalid",{"actual":forged.verify()},forged.verify()=="CERTIFIED")
    return out
if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
