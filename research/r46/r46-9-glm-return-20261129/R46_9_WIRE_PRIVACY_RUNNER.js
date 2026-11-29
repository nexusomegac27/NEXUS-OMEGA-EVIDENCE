#!/usr/bin/env node
'use strict';
/* R46-9 integrated harness, module 1: strict wire & privacy falsification.
 * Pre-registered mutant battery M1..M12 (see 02_PREREG_AND_DEVIATIONS.md).
 * Two validators: MOCK_STYLE (reconstruction of R46-8 accept-path style, defects
 * per AXIOM R46-8 counterexample register) and HARDENED (order-B requirements).
 * Local-only, deterministic, no network, no external effect. */
const crypto = require('crypto');

/* ---------- shared fixture machinery ---------- */
function sha256hex(s){ return crypto.createHash('sha256').update(s,'utf8').digest('hex'); }
function b64(s){ return Buffer.from(s,'utf8').toString('base64'); }

const CLOCK_SOURCES = new Set(['boot_monotonic_v1','utc_gps_v2','ptp_a_v3']);
const PRODUCERS = new Set(['OPPO_CPH2219_L0_BRIDGE','NEXUS_APP_INTAKE_TEST']);
const MAX_BYTES = 65536, MAX_DEPTH = 32;
const INT64_RE = /^-?(0|[1-9]\d{0,18})$/;

/* golden positive fixture */
function golden(){
  return {
    schema: 'nexus.evidence.v1',
    event_key: 'evt-20261129-0001',
    source: 'OPPO_CPH2219_L0_BRIDGE',
    clock_source: 'boot_monotonic_v1',
    source_now_ns: '1732874500000000000',
    capture_ts_ns: '1732874499000000000',
    observation: {
      frame: 'device',
      units: { accel: 'm/s^2', gyro: 'rad/s' },
      seq: '4332',
      values: [9.8327, 0.0019, -0.0042],
      covariance: [[1e-4, 0, 0],[0, 1e-4, 0],[0, 0, 1e-4]],
      nis: 3.17,
      innovation: [0.01, -0.02, 0.005],
      S: [[2e-4, 0, 0],[0, 2e-4, 0],[0, 0, 2e-4]]
    },
    claim: { evidence_class: 'SYNTHETIC_QUARANTINED', round: 'R46-9' },
    projection: { public: { round: 'R46-9', class: 'SYNTHETIC_QUARANTINED' } },
    digest: null // filled at build time
  };
}
function buildGolden(){ const g = golden(); g.digest = sha256hex(stableStringify(strip(g))); return g; }
function strip(o){ const c = JSON.parse(JSON.stringify(o)); delete c.digest; return c; }
/* RFC 8785-ish stable stringify (sorted keys, no whitespace; sufficient for fixtures) */
function stableStringify(v){
  if (v === null || typeof v !== 'object') return JSON.stringify(v);
  if (Array.isArray(v)) return '[' + v.map(stableStringify).join(',') + ']';
  return '{' + Object.keys(v).sort().map(k => JSON.stringify(k) + ':' + stableStringify(v[k])).join(',') + '}';
}

/* single-defect mutants (each starts from fresh deep copy of golden) */
function mutants(){
  const M = {};
  let g;
  g = buildGolden(); g.observation.seq = 9007199254740993; M.M1 = {id:'M1',expect:'REJECT',why:'int64 precision loss as JS number',doc:g};
  g = buildGolden(); M.M2 = {id:'M2',expect:'REJECT',why:'duplicate JSON object key',raw:'{"schema":"nexus.evidence.v1","event_key":"a","event_key":"b"}'};
  g = buildGolden(); g.observation.covariance = [[1e-4,2e-4,0],[-2e-4,1e-4,0],[0,0,1e-4]]; M.M3 = {id:'M3',expect:'REJECT',why:'asymmetric covariance',doc:g};
  g = buildGolden(); g.observation.nis = -5.0; M.M4 = {id:'M4',expect:'REJECT',why:'negative NIS with PSD S and real innovation',doc:g};
  g = buildGolden(); g.observation.innovation = null; g.digest = sha256hex(stableStringify(strip(g))); M.M5 = {id:'M5',expect:'NOT_COMPUTED',why:'NIS present but innovation null',doc:g};
  g = buildGolden(); g.clock_source = 'invented_source_x'; M.M6 = {id:'M6',expect:'REJECT',why:'unknown clock-map source',doc:g};
  g = buildGolden(); g.capture_ts_ns = '1732874600000000000'; M.M7 = {id:'M7',expect:'REJECT',why:'future capture time vs source_now',doc:g};
  g = buildGolden(); g.projection.public.location_note = 'synthetic-secret-nested'; g.digest = sha256hex(stableStringify(strip(g))); M.M8 = {id:'M8',expect:'DROP_FLAG',why:'nested sensitive field under allowed container',doc:g};
  g = buildGolden(); g.source = ['OPPO_CPH2219_L0_BRIDGE']; M.M9 = {id:'M9',expect:'TYPED_ERROR',why:'source identity as array',doc:g};
  g = buildGolden(); g.digest = null; M.M10 = {id:'M10',expect:'REJECT',why:'digest missing under require-digest policy',doc:g};
  g = buildGolden(); M.M11 = {id:'M11',expect:'REJECT',why:'non-finite number token 1e999',raw: stableStringify(strip(buildGolden())).replace('"nis":3.17','"nis":1e999')};
  g = buildGolden(); let deep = {leaf:1}; for(let i=0;i<40;i++) deep = {n:deep}; g.projection.public.deep = deep; M.M12 = {id:'M12',expect:'REJECT',why:'depth overflow beyond 32',doc:g};
  return M;
}

/* ---------- MOCK_STYLE validator (R46-8 accept-path style reconstruction) ----------
 * Deliberately reproduces documented R46-8 defects: no symmetry gate, NIS accepted
 * as-is (no innovation/null check, no sign check), unknown clock source accepted,
 * future age accepted, shallow-only sensitive projection, unguarded identity access,
 * digest optional, no finiteness gate, no depth limit, duplicate keys unnoticed. */
const MockValidate = {
  name: 'MOCK_STYLE_R46_8',
  validate(doc, rawText, policy){
    let out = {validator:this.name};
    try {
      const parsed = (rawText !== undefined && rawText !== null) ? JSON.parse(rawText) : doc;
      if (typeof parsed.schema !== 'string') throw new Error('schema');
      if (typeof parsed.source.length !== 'number') { /* unguarded: arrays have length -> passes */ }
      if (parsed.observation && parsed.observation.covariance && !Array.isArray(parsed.observation.covariance)) throw new Error('cov');
      if (parsed.claim && typeof parsed.claim.evidence_class !== 'string') throw new Error('claim');
      // shallow sensitive projection: top-level keys only
      const sensitive = ['secret','private_raw','location'];
      let projected = JSON.parse(JSON.stringify(parsed));
      for (const k of Object.keys(projected)) if (sensitive.includes(k.toLowerCase())) delete projected[k];
      let flagged = [];
      // nested sensitive silently passes (defect): only top-level scan above
      if (policy && policy.require_digest && !parsed.digest) {} // defect: bypass tolerated
      out.verdict = 'ACCEPT'; out.projected = projected; out.flagged = flagged;
      out.note = 'mock accepts; defects replicated intentionally';
    } catch (e) {
      out.verdict = 'REJECT'; out.error = String(e && e.message || e); out.typed = false;
    }
    return out;
  }
};

/* ---------- HARDENED validator (order-B requirements) ---------- */
class ValidationError extends Error {
  constructor(code, path, expected){ super(code + ' at ' + path + ' (expected ' + expected + ')');
    this.code = code; this.path = path; this.typed = true; }
}
function checkDupKeys(text){
  let depth = 0, inStr = false, esc = false;
  const stack = []; const seen = [];
  for (let i=0;i<text.length;i++){
    const c = text[i];
    if (depth > MAX_DEPTH) throw new ValidationError('DEPTH_OVERFLOW','<root>','depth<='+MAX_DEPTH);
    if (inStr){ if (esc) esc=false; else if (c==='\\') esc=true; else if (c==='"') inStr=false; continue; }
    if (c==='"'){ inStr=true; continue; }
    if (c==='{'){ stack.push({keys:{}}); seen.push(depth); depth++; continue; }
    if (c==='}'){
      depth--; stack.pop(); continue;
    }
    if (c===':' && stack.length){
      // extract key token before ':'
      let j=i-1; while(j>=0 && /\s/.test(text[j])) j--;
      let end=j+1, quote = text[j]==='"';
      if(quote){
        // scan backwards from j-1 for the opening quote (fixture keys contain no escapes)
        let start=-1;
        for(let m=j-1;m>=0;m--){ if(text[m]==='"'){start=m;break;} }
        let s = start>=0 ? text.slice(start+1, j) : '';
        var key = s;
        var top = stack[stack.length-1];
        if (top.keys[key]) throw new ValidationError('DUPLICATE_KEY', key, 'unique names (I-JSON/RFC 8785)');
        top.keys[key] = true;
      }
    }
  }
}
function walkDepth(v, d, path){
  if (d > MAX_DEPTH) throw new ValidationError('DEPTH_OVERFLOW', path, 'depth<='+MAX_DEPTH);
  if (v === null) return;
  if (Array.isArray(v)) { v.forEach((x,i)=>walkDepth(x, d+1, path+'['+i+']')); return; }
  if (typeof v === 'object') { for (const k of Object.keys(v)) walkDepth(v[k], d+1, path+'.'+k); return; }
}
function checkNumbers(v, path){
  if (typeof v === 'number'){
    if (!isFinite(v)) throw new ValidationError('NON_FINITE', path, 'finite number');
    if (!Number.isSafeInteger(v) && !Number.isInteger(v)) { /* floats ok */ }
    if (Math.abs(v) > Number.MAX_SAFE_INTEGER && Number.isInteger(v)) throw new ValidationError('INT64_PRECISION', path, 'exact int64 as decimal string');
    return;
  }
  if (v === null || typeof v !== 'object') return;
  if (Array.isArray(v)) { v.forEach((x,i)=>checkNumbers(x, path+'['+i+']')); return; }
  for (const k of Object.keys(v)) checkNumbers(v[k], path+'.'+k);
}
function isSymPSD(m, path){
  if (!Array.isArray(m) || m.length === 0) throw new ValidationError('COV_SHAPE', path, 'non-empty matrix');
  const n = m.length;
  for (const row of m) if (!Array.isArray(row) || row.length !== n) throw new ValidationError('COV_SHAPE', path, 'square matrix');
  for (let i=0;i<n;i++) for (let j=0;j<n;j++){
    const a = m[i][j], b = m[j][i];
    if (typeof a !== 'number' || !isFinite(a)) throw new ValidationError('NON_FINITE', path+'['+i+']['+j+']', 'finite');
    if (a !== b) throw new ValidationError('ASYMMETRIC', path, 'symmetric before PSD');
  }
  // PSD via exact 2x2-blocked check: here analytic for n<=3 via leading minors on sym part
  for (let k=1;k<=n;k++){
    // Sylvester: all leading principal minors >= 0 is sufficient only for symmetric; compute det of leading k x k
    const d = detLeading(m, k);
    if (d < -1e-24) throw new ValidationError('NOT_PSD', path, 'leading minor >= 0, got '+d);
  }
  return true;
}
function detLeading(m, k){
  if (k===1) return m[0][0];
  if (k===2) return m[0][0]*m[1][1]-m[0][1]*m[1][0];
  if (k===3) return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
              - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
              + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  throw new ValidationError('UNSUPPORTED_DIM', '<cov>', 'n<=3 fixture scope');
}
const ALLOWED_PUBLIC = { round:1, class:1 }; // allowlist subtree under projection.public
function projectRec(node, allow, path, rep){
  if (node === null || typeof node !== 'object') return node;
  const out = Array.isArray(node) ? [] : {};
  for (const k of Object.keys(node)){
    const p = path+'.'+k;
    const lk = k.toLowerCase();
    if (allow && !(k in allow) || lk.includes('secret') || lk.includes('private') || lk.includes('location')){
      rep.dropped.push(p); rep.flagged.push({path:p, reason: 'not in recursive allowlist / sensitive pattern'});
      continue;
    }
    out[k] = projectRec(node[k], allow ? allow[k] : null, p, rep);
  }
  return out;
}
const HardenedValidate = {
  name: 'HARDENED_R46_9',
  validate(doc, rawText, policy){
    const out = {validator:this.name};
    try {
      const text = (rawText !== undefined && rawText !== null) ? rawText : stableStringify(doc);
      if (Buffer.byteLength(text,'utf8') > MAX_BYTES) throw new ValidationError('SIZE_OVERFLOW','<root>','bytes<='+MAX_BYTES);
      checkDupKeys(text);
      const parsed = JSON.parse(text);
      walkDepth(parsed, 0, '<root>');
      checkNumbers(parsed, '<root>');
      // identity typing
      if (typeof parsed.source !== 'string' || parsed.source.length === 0 || parsed.source.length > 128)
        throw new ValidationError('TYPE_MISMATCH','source','bounded string (1..128)');
      if (!PRODUCERS.has(parsed.source)) throw new ValidationError('UNKNOWN_SOURCE','source','registered producer');
      if (typeof parsed.event_key !== 'string' || !/^[A-Za-z0-9_.:-]{1,128}$/.test(parsed.event_key))
        throw new ValidationError('EVENT_KEY','event_key','bounded canonical id');
      // clock + temporal validity
      if (typeof parsed.clock_source !== 'string' || !CLOCK_SOURCES.has(parsed.clock_source))
        throw new ValidationError('UNKNOWN_CLOCK_SOURCE','clock_source','registered clock source');
      if (!INT64_RE.test(parsed.source_now_ns) || !INT64_RE.test(parsed.capture_ts_ns))
        throw new ValidationError('INT64_FORMAT','ts_ns','exact decimal int64 string');
      const now = BigInt(parsed.source_now_ns), cap = BigInt(parsed.capture_ts_ns);
      if (cap > now) throw new ValidationError('FUTURE_SOURCE_TIME','capture_ts_ns','capture_ts <= source_now');
      if (now - cap > BigInt(60)*BigInt(1_000_000_000)) throw new ValidationError('STALE_SOURCE_TIME','capture_ts_ns','age <= 60s');
      // covariance gates: symmetry BEFORE PSD
      if (parsed.observation && parsed.observation.covariance) isSymPSD(parsed.observation.covariance,'observation.covariance');
      // NIS preconditions
      let nisDisposition = 'ABSENT';
      if (parsed.observation && parsed.observation.nis !== undefined){
        const o = parsed.observation;
        if (o.innovation === null || o.innovation === undefined) nisDisposition = 'NOT_COMPUTED';
        else {
          if (!Array.isArray(o.innovation)) throw new ValidationError('TYPE_MISMATCH','observation.innovation','array or null');
          isSymPSD(o.S, 'observation.S');
          if (o.innovation.length !== o.S.length) throw new ValidationError('DIM_MISMATCH','observation.innovation','len(innovation)==len(S)');
          if (typeof o.nis !== 'number' || !isFinite(o.nis)) throw new ValidationError('NON_FINITE','observation.nis','finite number');
          if (o.nis < 0) throw new ValidationError('IMPOSSIBLE_NIS','observation.nis','nis>=0 for PSD S');
          nisDisposition = 'VALID';
        }
      }
      // digest policy (RFC 9530 style: sha-256 over canonical form, hex field for fixture scope)
      if (policy && policy.require_digest){
        if (!parsed.digest) throw new ValidationError('DIGEST_REQUIRED','digest','sha256 hex of canonical payload');
        const expect = sha256hex(stableStringify(strip(parsed)));
        if (parsed.digest !== expect) throw new ValidationError('DIGEST_MISMATCH','digest','sha256(canonical)='+expect.slice(0,16)+'...');
      }
      // recursive allowlist projection with drop+flag
      const rep = {dropped:[], flagged:[]};
      const projected = parsed.projection ? {public: projectRec(parsed.projection.public, ALLOWED_PUBLIC, 'projection', rep)} : {};
      // claim binding
      const CLASSES = ['SYNTHETIC_QUARANTINED','MODEL_CONDITIONAL','EXECUTED_EVIDENCE_LOCAL','REPORT'];
      if (parsed.claim && !CLASSES.includes(parsed.claim.evidence_class))
        throw new ValidationError('CLAIM_CLASS','claim.evidence_class','enum');
      out.verdict = 'ACCEPT';
      out.nis_disposition = nisDisposition;
      out.projected = projected; out.projection_report = rep;
      out.canonical_bytes = Buffer.byteLength(stableStringify(parsed),'utf8');
    } catch (e) {
      if (e instanceof ValidationError){ out.verdict='REJECT'; out.code=e.code; out.path=e.path; out.typed=true; }
      else { out.verdict='REJECT'; out.code='UNCAUGHT_'+(e && e.constructor ? e.constructor.name : 'Error'); out.error=String(e&&e.message||e); out.typed=false; }
    }
    return out;
  }
};

/* ---------- scoring ---------- */
function main(){
  const policy = {require_digest: true};
  const positives = { P1: buildGolden() };
  // P2: valid record WITHOUT digest, under policy require_digest=false
  const g2 = buildGolden(); g2.digest = null;
  positives.P2 = {doc: g2, policyOverride: {require_digest:false}};
  // P3: NIS absent entirely
  const g3 = buildGolden(); delete g3.observation.nis; delete g3.observation.innovation; delete g3.observation.S;
  g3.digest = sha256hex(stableStringify(strip(g3)));
  positives.P3 = g3;
  // P4: NIS with null innovation (expected: hardened ACCEPT + disposition NOT_COMPUTED, mock ACCEPT)
  const g4 = buildGolden(); g4.observation.innovation = null;
  g4.digest = sha256hex(stableStringify(strip(g4)));
  positives.P4 = g4;

  const rows = [];
  let posAcceptMock = 0, posAcceptHard = 0, posTotal = 0;
  for (const [pid, fx] of Object.entries(positives)){
    const doc = fx.doc || fx, pol = fx.policyOverride || policy;
    const raw = stableStringify(strip(doc));
    const rm = MockValidate.validate(doc, undefined, pol);
    const rh = HardenedValidate.validate(doc, undefined, pol);
    posTotal++;
    if (rm.verdict === 'ACCEPT') posAcceptMock++;
    if (rh.verdict === 'ACCEPT') posAcceptHard++;
    rows.push({case:pid, kind:'POSITIVE', mock:rm.verdict, hardened:rh.verdict, hardened_code:rh.code||null, nis_disp:rh.nis_disposition||null});
  }
  const MUT = mutants();
  let fpMock = 0, fpHard = 0, uncaughtMock = 0, uncaughtHard = 0;
  for (const [mid, m] of Object.entries(MUT)){
    const doc = m.doc, raw = m.raw !== undefined ? m.raw : undefined;
    const rm = MockValidate.validate(doc, raw, policy);
    const rh = HardenedValidate.validate(doc, raw, policy);
    const REJECTY = ['REJECT','TYPED_ERROR']; // dispositions where ACCEPT-verdict is a false pass
    const mockFP = rm.verdict === 'ACCEPT' && REJECTY.includes(m.expect);
    const hardFP = rh.verdict === 'ACCEPT' && REJECTY.includes(m.expect);
    const hardOk = (m.expect === 'REJECT' && rh.verdict === 'REJECT' && rh.typed)
                 || (m.expect === 'NOT_COMPUTED' && rh.verdict === 'ACCEPT' && rh.nis_disposition === 'NOT_COMPUTED')
                 || (m.expect === 'DROP_FLAG' && rh.verdict === 'ACCEPT' && rh.projection_report && rh.projection_report.dropped.length > 0)
                 || (m.expect === 'TYPED_ERROR' && rh.verdict === 'REJECT' && rh.typed);
    if (mockFP) fpMock++;
    if (hardFP) fpHard++;
    if (rm.typed === false && rm.verdict === 'REJECT') uncaughtMock++;
    if (rh.typed === false && rh.verdict === 'REJECT') uncaughtHard++;
    rows.push({case:mid, kind:'MUTANT', expect:m.expect, why:m.why, mock:rm.verdict,
               mock_false_pass:mockFP, hardened:rh.verdict, hardened_code:rh.code||null,
               hardened_typed:rh.typed===true, hardened_meets_expect:hardOk, hardened_false_pass:hardFP});
  }
  const result = {
    object: 'NEXUS_OMEGA_R46_9_GLM_R1_WIRE_PRIVACY_RUNNER',
    scope: 'local deterministic falsification; no network, no external effect; C1_DESCRIPTIVE_ONLY',
    node: process.version,
    positive_corpus: {total: posTotal, mock_accept: posAcceptMock, hardened_accept: posAcceptHard},
    mutant_false_pass: {mock_style: fpMock, hardened: fpHard, total_mutants: Object.keys(MUT).length},
    uncaught_type_errors: {mock_style: uncaughtMock, hardened: uncaughtHard},
    predictions: {
      'P-B1_mock_false_pass>=8': {predicted:'>=8', observed:fpMock, status: fpMock>=8 ? 'PASS_CANDIDATE':'REFUTED'},
      'P-B2_hardened_false_pass==0_and_positive_accept': {predicted:'0 false-pass, all positives accepted',
        observed:{false_pass:fpHard, positives_accepted:posAcceptHard, positives_total:posTotal},
        status: (fpHard===0 && posAcceptHard===posTotal) ? 'PASS_CANDIDATE':'REFUTED'}
    },
    rows
  };
  console.log(JSON.stringify(result, null, 1));
}
main();
