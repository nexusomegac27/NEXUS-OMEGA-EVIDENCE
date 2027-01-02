"""Public retrospective CP61 receipt verifier. No runtime, signature, private gold or authority."""
import argparse, hashlib, io, json, zipfile
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok, msg):
    if not ok: raise ValueError(msg)
def pairs(items):
    o = {}
    for k,v in items:
        require(k not in o, "duplicate JSON key")
        o[k] = v
    return o
def parse(b):
    def bad(_): raise ValueError("nonfinite JSON")
    return json.loads(b, object_pairs_hook=pairs, parse_constant=bad)
def evaluate(raw, pin, anchor, anchor_pin):
    require(len(raw) <= 1024*1024 and sha(raw)==pin, "ZIP pin")
    require(sha(anchor)==anchor_pin, "canonical order pin")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        ns=z.namelist()
        require(len(ns)==23 and len(set(ns))==23 and all('/' not in n and '\\' not in n for n in ns), "member set")
        require(sum(i.file_size for i in z.infolist())<=1024*1024 and z.testzip() is None, "ZIP CRC/size")
        m=parse(z.read('manifest.json'))
        files=m['files']
        require(len(files)==22 and {x['file'] for x in files}|{'manifest.json'}==set(ns), "manifest coverage")
        require(all(len(z.read(x['file']))==x['bytes'] and sha(z.read(x['file']))==x['sha256'] for x in files), "manifest identity")
        a=z.read('order_anchor.json')
        require(parse(anchor)==parse(a), "order semantic mismatch")
        require((json.dumps(parse(anchor),sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()==a, "undeclared projection")
        j=lambda n:parse(z.read(n+'.json'))
        r=j('machine_receipt'); d=j('diagnostic_measurements'); g=j('gate_table'); k=j('qualification'); o=j('gnomon_observation')
        require(r['order_anchor_sha256']==anchor_pin and r['order_id']=='R53:CP61:R53_4_ORDER', "order binding")
        require(r['terminal_state']=='PARTIAL_WITH_EXACT_ACTION' and r['claim_ceiling']=='C1_DESCRIPTIVE_ONLY' and r['physical']=='NO' and r['live_app']=='UNTOUCHED', "scope")
        require(r['gate_qualified'] is False and r['vc64_reserved'] is False and k['vc64_reserved'] is False, "no promotion")
        require(k['hard_gate_deadline_to_seal_ok_ms']==120000 and k['required_independent_checks']==26 and k['max_event_gap_ms']==50, "gate thresholds")
        require(k['current_full_route_native_ms'] is None and k['current_service_local_seal_ms'] is None and k['current_healthy_reserve_ms'] is None and k['healthy_reserve']=='NOT_ESTABLISHED', "invented runtime")
        require(len(g['checks'])==26 and len({x['name'] for x in g['checks']})==26 and all(x['cp61_status']=='NOT_RUN_NO_QUALIFIED_CANDIDATE' for x in g['checks']), "gate coverage")
        failures={x['name'] for x in g['checks'] if not x['historical_vc63_pass']}
        require(failures=={'monotonic_deadline_to_seal_ok_le_120000ms','instrumentation_junit_pass','device_process_terminated_after_test'}, "historical gate changes")
        results={}
        for name,expected in [('focused_host_tests',(5,59,0,0,0)),('full_host_tests',(105,805,0,0,1))]:
            t=d[name]; c=t['classes']; fields=('tests','failures','errors','skipped')
            actual=(len(c),*(sum(x[f] for x in c) for f in fields))
            require(actual==expected and len({x['class'] for x in c})==len(c), "host counts")
            require(all(t['totals'][f]==v for f,v in zip(fields,actual[1:])) and t['totals']['xml_classes']==actual[0], "host totals")
            require(t['totals']['reported_passes']==actual[1]-sum(actual[2:]), "host passes")
            results[name]={'classes':actual[0],'tests':actual[1],'failures':actual[2],'errors':actual[3],'skipped':actual[4],'reported_passes':actual[1]-sum(actual[2:]),'xml_time_ms':sum(x['time_ms'] for x in c)}
        require(o['agent_global_score'] is None and o['held_out'] is False and o['private_gold_accessed'] is False, "self score/private gold")
        require(all(o['observed_timestamps_cost_counters'][f] is None for f in ('tokens_observed','tool_calls','wall_ms','monotonic_elapsed_ms')), "invented resource counts")
        return {'schema':'nexus.gnomon.cp61.public_observation.v1','input_sha256':pin,'manifest_members_verified':22,'canonical_order_sha256':anchor_pin,'embedded_sorted_order_sha256':sha(a),'anchor_relationship':'EXACT_PARSED_EQUAL_SORTED_PRETTY_PROJECTION','host_summary_reconciled':results,'historical_g3600':'FAIL_23_OF_26','new_gate_checks_executed':0,'new_gate_checks_required':26,'raw_xml_or_runtime_replayed':False,'private_gold_accessed':False,'held_out':False,'agent_global_score':None,'authority':'NONE_FROM_EVALUATOR'}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('archive'); p.add_argument('anchor'); p.add_argument('--pin',required=True); p.add_argument('--anchor-pin',required=True); a=p.parse_args()
    print(json.dumps(evaluate(Path(a.archive).read_bytes(),a.pin,Path(a.anchor).read_bytes(),a.anchor_pin),indent=2,sort_keys=True))
