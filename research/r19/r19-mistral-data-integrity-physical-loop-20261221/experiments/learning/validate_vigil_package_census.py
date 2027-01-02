"""Read-only inventory validator. Never authorizes device or deletion operations."""
import argparse, copy, json, re
from pathlib import Path
ROLES={'ACTIVE_CANDIDATE','LEGACY_EVIDENCE','SUPERSEDED_EVIDENCE','INSTRUMENTATION','UNCLASSIFIED'}
def evaluate(d):
    errors=[]; gaps=[]; rows=d.get('packages',[]); seen=set()
    if not rows: errors.append('EMPTY_CENSUS')
    for r in rows:
        ident=(r.get('user_id'),r.get('package_id'))
        if ident in seen: errors.append('DUPLICATE_PACKAGE_USER')
        seen.add(ident)
        if not isinstance(ident[1],str) or not re.fullmatch(r'com\.nexusomega\.maps(?:\.[a-zA-Z0-9_]+)*',ident[1]): errors.append('INVALID_PACKAGE')
        if r.get('role') not in ROLES: errors.append('UNKNOWN_ROLE')
        if not re.fullmatch('[a-f0-9]{64}',str(r.get('apk_sha256'))): gaps.append('APK_HASH_MISSING')
        if type(ident[0]) is not int or r.get('launcher_entries') is None or type(r.get('version_code')) is not int: gaps.append('LIVE_IDENTITY_INCOMPLETE')
        if type(r.get('capture_owner')) is not bool: gaps.append('OWNER_UNKNOWN')
        if r.get('role')=='INSTRUMENTATION' and r.get('capture_owner') is True: errors.append('TEST_CAPTURE_OWNER')
        if r.get('role')!='ACTIVE_CANDIDATE' and r.get('capture_owner') is True: errors.append('UNAPPROVED_CAPTURE_OWNER')
        if r.get('role') in {'LEGACY_EVIDENCE','SUPERSEDED_EVIDENCE'} and not all(r.get(k) is True for k in ('archive_verified','restore_verified','replica_verified')): gaps.append('ARCHIVE_NOT_RESTORE_READY')
    if sum(r.get('capture_owner') is True for r in rows)>1: errors.append('MULTIPLE_CAPTURE_OWNERS')
    if sum(r.get('role')=='ACTIVE_CANDIDATE' for r in rows)!=1: errors.append('ACTIVE_ROLE_NOT_UNIQUE')
    if d.get('scope')!='LIVE_OBSERVED': gaps.append('NOT_LIVE_OBSERVED')
    if d.get('physical_qualification') is not False: errors.append('CENSUS_CANNOT_QUALIFY_PHYSICS')
    return {'state':'REFUSED' if errors else 'PARTIAL' if gaps else 'CENSUS_METADATA_COMPLETE','errors':sorted(set(errors)),'gaps':sorted(set(gaps)), 'reported_packages':len(rows),'uninstall_authority':False,'physical_qualification':False}
def selftest(d):
    tests=[]
    def case(name,mutate,expect):
        x=copy.deepcopy(d); mutate(x); out=evaluate(x);assert expect in out['errors']+out['gaps'],(name,out);tests.append(name)
    assert evaluate(d)['state']=='PARTIAL';tests.append('reported_fixture_partial')
    case('same_package_user_twice',lambda x:x['packages'].append(copy.deepcopy(x['packages'][0])),'DUPLICATE_PACKAGE_USER')
    case('two_capture_owners',lambda x:[r.update(capture_owner=True) for r in x['packages'][:2]],'MULTIPLE_CAPTURE_OWNERS')
    case('test_owner',lambda x:x['packages'][-1].update(capture_owner=True),'TEST_CAPTURE_OWNER')
    case('two_active_roles',lambda x:x['packages'][0].update(role='ACTIVE_CANDIDATE'),'ACTIVE_ROLE_NOT_UNIQUE')
    case('archive_without_restore',lambda x:x['packages'][0].update(archive_verified=True,restore_verified=False),'ARCHIVE_NOT_RESTORE_READY')
    case('qualification_invented',lambda x:x.update(physical_qualification=True),'CENSUS_CANNOT_QUALIFY_PHYSICS')
    case('missing_apk_hash',lambda x:x['packages'][0].update(apk_sha256=None),'APK_HASH_MISSING')
    return {'fixture':'CP79_REPORT_NOT_LIVE','tests_passed':len(tests),'tests':tests,'scope':'SYNTHETIC_NEGATIVE_CONTROLS_NOT_DEVICE_PROOF','fixture_result':evaluate(d)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--selftest',action='store_true');a=p.parse_args()
    d=json.loads(Path(a.input).read_bytes());print(json.dumps(selftest(d) if a.selftest else evaluate(d),indent=2))
