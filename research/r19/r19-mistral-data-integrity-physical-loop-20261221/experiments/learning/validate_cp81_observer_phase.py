"""CP81 BTRF/VIGIL, pure read-only phase/identity oracle; no device/installation authority."""
import argparse, copy, json
from pathlib import Path
CANDIDATE='com.nexusomega.maps.oppoqualr2'
PROFILES=[30,120,600,3600]
def check(r):
    errors=[]
    pre=r.get('pre',{}); post=r.get('post',{})
    profile=r.get('profile_s'); package=r.get('package_id')
    if package!=CANDIDATE or type(r.get('user_id')) is not int or r['user_id']!=0:errors.append('WRONG_TARGET')
    if type(profile) is not int or profile not in PROFILES:errors.append('WRONG_PROFILE')
    else:
        earlier=PROFILES[:PROFILES.index(profile)]
        if r.get('qualified_prior_profiles')!=earlier:errors.append('LADDER_ORDER')
    if pre.get('candidate_identity_match') is not True or pre.get('foreground_verified') is not True or pre.get('shade_closed') is not True:errors.append('PRECHECK_FAILED')
    if pre.get('owner_state')!='FREE_VERIFIED' or pre.get('competing_owners')!=0:errors.append('OWNER_NOT_FREE')
    if pre.get('existing_capture') is not False:errors.append('EXISTING_CAPTURE')
    if pre.get('parallel_instrumentation') is not False:errors.append('INSTRUMENTATION_CONFLICT')
    if r.get('start_count')!=1:errors.append('START_COUNT_NOT_ONE')
    nonce=post.get('session_nonce')
    if not isinstance(nonce,str) or not nonce or nonce==pre.get('prior_session_nonce') or post.get('owner_acquired') is not True or post.get('owner_package')!=package:errors.append('NO_NEW_BOUND_OWNER')
    if pre.get('reserved_nonce') is not None and pre['reserved_nonce']!=nonce:errors.append('RESERVED_NONCE_MISMATCH')
    if post.get('receipt_bound_to_candidate') is not True or post.get('profile_s')!=profile:errors.append('START_RECEIPT_IDENTITY')
    t=post.get('start_elapsed_ms');d=r.get('preregistered_start_budget_ms')
    if type(t) not in (int,float) or type(d) not in (int,float) or not 0<=t<=d or d<=0:errors.append('START_RECEIPT_DEADLINE')
    return {'state':'REFUSED' if errors else 'START_PHASE_METADATA_CONSISTENT','errors':errors,'physical_gate_pass':False,'execution_authority':False,'note':'Independent primary device receipts are required; metadata is not proof.'}
def selftest():
    b={'package_id':CANDIDATE,'profile_s':30,'user_id':0,'qualified_prior_profiles':[],'start_count':1,'preregistered_start_budget_ms':5000,'pre':{'candidate_identity_match':True,'foreground_verified':True,'shade_closed':True,'owner_state':'FREE_VERIFIED','competing_owners':0,'existing_capture':False,'parallel_instrumentation':False,'prior_session_nonce':'TEST_OLD','reserved_nonce':None},'post':{'session_nonce':'TEST_NEW','owner_acquired':True,'owner_package':CANDIDATE,'receipt_bound_to_candidate':True,'profile_s':30,'start_elapsed_ms':300}}
    assert check(b)['state']=='START_PHASE_METADATA_CONSISTENT'
    cases=[('WRONG_TARGET',lambda x:x.update(package_id='com.nexusomega.maps')),('PRECHECK_FAILED',lambda x:x['pre'].update(shade_closed=False)),('OWNER_NOT_FREE',lambda x:x['pre'].update(owner_state='UNKNOWN')),('OWNER_NOT_FREE',lambda x:x['pre'].update(competing_owners=1)),('EXISTING_CAPTURE',lambda x:x['pre'].update(existing_capture=True)),('INSTRUMENTATION_CONFLICT',lambda x:x['pre'].update(parallel_instrumentation=True)),('START_COUNT_NOT_ONE',lambda x:x.update(start_count=2)),('NO_NEW_BOUND_OWNER',lambda x:x['post'].update(session_nonce='TEST_OLD')),('RESERVED_NONCE_MISMATCH',lambda x:x['pre'].update(reserved_nonce='TEST_OTHER')),('START_RECEIPT_IDENTITY',lambda x:x['post'].update(profile_s=120)),('START_RECEIPT_DEADLINE',lambda x:x['post'].update(start_elapsed_ms=5001)),('LADDER_ORDER',lambda x:x.update(profile_s=120))]
    for expected, mutate in cases:
        x=copy.deepcopy(b);mutate(x);assert expected in check(x)['errors'],(expected,check(x))
    return {'scope':'AXIOM_SYNTHETIC_METADATA_ONLY','positive':1,'negative':len(cases),'passed':len(cases)+1,'physical_execution':'NOT_RUN','authority':False}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('receipt',nargs='?');p.add_argument('--selftest',action='store_true');a=p.parse_args()
    print(json.dumps(selftest() if a.selftest else check(json.loads(Path(a.receipt).read_bytes())),indent=2))
