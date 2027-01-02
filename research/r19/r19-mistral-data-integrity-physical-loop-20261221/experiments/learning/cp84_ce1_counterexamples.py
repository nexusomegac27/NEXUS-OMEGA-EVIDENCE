import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from nx_ce1.disagreement import *
from nx_ce1.coldseed import *
from nx_ce1 import ed25519
g=DisagreementGate(GateConfig(7))
votes=[Vote('v'+str(i),'o'+str(i),'c','CONFIRM', ['OWN_TEST_RUN','EXTERNAL_SOURCE'][i%2]) for i in range(4)]
votes += [Vote('v4','o0','c','REJECT','OWN_TEST_RUN'),Vote('v5','o4','c','REJECT','OWN_TEST_RUN'),Vote('v6','o5','c','REJECT','OWN_TEST_RUN')]
a=g.decide(votes,'c')
assert a.is_candidate and ('v4','REJECT') in a.dissent_log
# Duplicate voter conflicting report is silently ignored depending on arrival order
extra=Vote('v0','o0','c','REJECT','OWN_TEST_RUN')
b=g.decide([extra]+votes,'c');c=g.decide(votes+[extra],'c')
assert b.status!=c.status,(b,c)
seed=bytes(range(32))
# Public key helper varies with vendored implementation
pub=ed25519.public_key(seed)
caps=make_capsule({'x':b'x'},'p',1,1,{},seed)
sandbox=Sandbox(ColdSeedVerifier(Policy('p',1,0,(pub,))))
permit=sandbox.verify(caps).permit
assert permit is not None
sandbox.approve_recovery(permit)
forged=RecoveryPermit('0'*64,'other-policy',permit.nonce)
out=sandbox.execute(forged)
assert out=='executed:build'
print(json.dumps({'scope':'SYNTHETIC_OFFLINE_COUNTEREXAMPLES_NO_PRODUCTION','mixed_origin_counts_as_confirming':a.status,'duplicate_voter_first_report':b.status,'duplicate_voter_last_report':c.status,'nonce_alias_wrong_digest_policy_executes':out,'gate_acceptance':a.acceptance},indent=2))
