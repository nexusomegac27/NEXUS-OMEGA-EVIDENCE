"""In-process counterexamples against the supplied, unmodified ASCA prototype; no external effects."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve(strict=True)))
from asca.provenance import Voice,n_eff
from asca.symbiosis_gate import Proposal,CounterProbe,ProbeVerdict,SymbiosisGate
from asca.bounded_mutation_canary import BoundedMutationCanary,Sandbox,RemoteSim,Effect,EffectKind
from asca.ledger import Ledger
from asca.scenarios import run_all,summary
def fixture(remote=None):
    s=Sandbox(); r=remote or RemoteSim(); l=Ledger()
    return s,r,l,BoundedMutationCanary(s,r,l)
v=Voice("a","s1","e1","m1"); w=Voice("b","s2","e2","m2")
p=Proposal("p",v,"inv",CounterProbe(ProbeVerdict.CONFIRMS,w),{"target":"original"})
d=SymbiosisGate(["inv"]).evaluate(p)
p.patch["target"]="changed"
found={"mutable_proposal_unbound_decision":d.accepted and p.patch["target"]=="changed" and not hasattr(d,"patch_digest")}
s,r,l,c=fixture();c.enter_shadow(True);c.enter_canary(crash_before_checkpoint=True);c.enter_gate();c.apply(True)
found["caller_boolean_and_missing_checkpoint_apply"]=c.stage=="APPLY" and c.checkpoint is None
s,r,l,c=fixture();c.enter_shadow(True);c.enter_canary();c.enter_gate();s.detection_pm=0;c.apply(True)
found["stale_gate_apply"]=c.stage=="APPLY" and s.detection_pm==0
class LostAck(RemoteSim):
    def execute(self,e):
        super().execute(e)
        raise TimeoutError("simulated lost acknowledgement")
s,r,l,c=fixture(LostAck());c.enter_shadow(True);c.enter_canary()
try:c.emit(Effect("simulated",EffectKind.EXTERNAL))
except TimeoutError:pass
rr=c.rollback()
found["unrecorded_external_effect_clean_rollback"]=len(r.calls)==1 and rr["status"]=="ROLLED_BACK_CLEAN" and not rr["external"]
x=Voice("duplicate","s2","e2","m2")
y=Voice("duplicate","s1","e1","m1")
found["duplicate_voice_order_changes_count"]=n_eff([v,x,y])==2 and n_eff([v,y,x])==1
assert all(found.values()),found
path=Path(sys.argv[1])/"receipts/scenarios_results.json"
res=run_all()
assert res==json.loads(path.read_text())
print(json.dumps({"scope":"IN_PROCESS_SHADOW_SYNTHETIC_ONLY","scenario_object_match":True,"summary":summary(res),"counterexamples":found,"external_effects":"SIMULATED_ONLY","adopted":False},indent=2,sort_keys=True))
