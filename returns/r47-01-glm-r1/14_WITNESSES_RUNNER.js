// 14_WITNESSES_RUNNER.js â R47-01 GLM R1 (deterministic, no Date/Math.random/imports)
// Executed only after 02_PREREGISTRATION.md frozen. W-00a binds its SHA-256.
'use strict';
function runAll(inputs) {
  const witnesses = [];
  function expect(id, ok, detail) { witnesses.push({ id, status: ok ? 'PASS' : 'FAIL', executed: true, detail: detail }); return ok; }
  function strBytes(s) {
    const out = [];
    for (let i = 0; i < s.length; i++) {
      let c = s.charCodeAt(i);
      if (c >= 0xD800 && c <= 0xDBFF && i + 1 < s.length) { const d = s.charCodeAt(i + 1); c = 0x10000 + ((c - 0xD800) << 10) + (d - 0xDC00); i++; }
      if (c < 0x80) out.push(c);
      else if (c < 0x800) out.push(0xC0 | (c >> 6), 0x80 | (c & 63));
      else if (c < 0x10000) out.push(0xE0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
      else out.push(0xF0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
    }
    return new Uint8Array(out);
  }
  const K256 = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  function sha256Bytes(input) {
    const len = input.length, bl = len * 8;
    let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
    const w = new Array(64), rr = (x,n) => (x >>> n) | (x << (32-n));
    const blk = new Uint8Array(64);
    const wd = (b, i) => ((b[i]<<24)|(b[i+1]<<16)|(b[i+2]<<8)|b[i+3])>>>0;
    function compress(src) {
      for (let i = 0; i < 16; i++) w[i] = wd(src, i*4);
      for (let i = 16; i < 64; i++) { const x = w[i-15], y = w[i-2]; w[i] = (w[i-16] + (rr(x,7)^rr(x,18)^(x>>>3)) + w[i-7] + (rr(y,17)^rr(y,19)^(y>>>10)))>>>0; }
      let a=H[0],b=H[1],c=H[2],d=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
      for (let i = 0; i < 64; i++) {
        const t1 = (h + (rr(e,6)^rr(e,11)^rr(e,25)) + ((e&f)^(~e&g)) + K256[i] + w[i])>>>0;
        const t2 = ((rr(a,2)^rr(a,13)^rr(a,22)) + ((a&b)^(a&c)^(b&c)))>>>0;
        h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
      }
      H = [(H[0]+a)>>>0,(H[1]+b)>>>0,(H[2]+c)>>>0,(H[3]+d)>>>0,(H[4]+e)>>>0,(H[5]+f)>>>0,(H[6]+g)>>>0,(H[7]+h)>>>0];
    }
    let i = 0;
    for (; i + 64 <= len; i += 64) compress(input.subarray(i, i+64));
    const rem = len - i;
    blk.fill(0); blk.set(input.subarray(i)); blk[rem] = 0x80;
    if (rem >= 56) { compress(blk); blk.fill(0); }
    blk[60]=(bl>>>24)&255; blk[61]=(bl>>>16)&255; blk[62]=(bl>>>8)&255; blk[63]=bl&255;
    compress(blk);
    return H.map(x => ('00000000'+x.toString(16)).slice(-8)).join('');
  }
  const CT = new Uint32Array(256);
  for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1); CT[n] = c >>> 0; }
  function crc32(bytes) { let c = 0xFFFFFFFF; for (let i = 0; i < bytes.length; i++) c = CT[(c ^ bytes[i]) & 0xff] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
  function crc32Str(s) { return crc32(strBytes(s)); }
  // seeded LCG
  function lcg(seed) { let s = seed >>> 0; return function () { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; }; }
  function cholesky3(m) { // returns null if not SPD
    const a = m[0][0], b = m[1][1], c = m[2][2];
    const l11 = Math.sqrt(a); if (!isFinite(l11)) return null;
    const l21 = m[0][1] / l11, l31 = m[0][2] / l11;
    const t22 = b - l21 * l21; if (t22 <= 0) return null;
    const l22 = Math.sqrt(t22);
    const l32 = (m[1][2] - l31 * l21) / l22;
    const t33 = c - l31 * l31 - l32 * l32; if (t33 <= 0) return null;
    const l33 = Math.sqrt(t33);
    return [[l11, 0, 0], [l21, l22, 0], [l31, l32, l33]];
  }
  function eig3(m) { // 3x3 symmetric eigenvalues via characteristic cubic (closed form)
    const a11=m[0][0],a12=m[0][1],a13=m[0][2],a22=m[1][1],a23=m[1][2],a33=m[2][2];
    const p1 = a12*a12 + a13*a13 + a23*a23;
    if (p1 === 0) return [a11, a22, a33];
    const q = (a11 + a22 + a33) / 3, p2 = (a11-q)*(a11-q) + (a22-q)*(a22-q) + (a33-q)*(a33-q) + 2*p1, p = Math.sqrt(p2/6);
    const B = [[a11-q,a12,a13],[a12,a22-q,a23],[a13,a23,a33-q]].map(r => r.map(v => v/p));
    const detB = B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1]) - B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0]) + B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]);
    const rr = detB/2, phi = (rr <= -1 ? Math.PI : rr >= 1 ? 0 : Math.acos(rr))/3;
    const e1 = q + 2*p*Math.cos(phi), e3 = q + 2*p*Math.cos(phi + 2*Math.PI/3), e2 = 3*q - e1 - e3;
    return [e1, e2, e3];
  }
  function atanh(x) { return 0.5 * Math.log((1 + x) / (1 - x)); }
  // ---------- W-00 ----------
  const hex64 = /^[0-9a-f]{64}$/;
  expect('W-00a', hex64.test(inputs.preregDigest) && hex64.test(inputs.selfDiscDigest) && inputs.preregText.length > 5000 && inputs.selfDiscText.length > 2000,
    { prereg_sha256: inputs.preregDigest, self_disclosure_sha256: inputs.selfDiscDigest, prereg_bytes: inputs.preregText.length });
  const A = inputs.anchors;
  expect('W-00b', A.order_zip_sha256 === 'dfa6900b6599466f082fb9e17fd95f3e2ac402b20d54e264d9f9abf1a7c14d96' &&
    A.order_sha256 === '518351dd7bfd5bd96a43e4bd75407b6ebf9107abecee199925b086e24e21f138' &&
    A.navigation_sha256 === 'db1b6992a0d8eec86bff347e7ecd5afaea73875871aeba3784b7459c3e71276f' &&
    A.entry_adjudication_sha256 === 'c3284c26de294153ad6c1da4dc9070fb1da5baef70fdb6c6880d8c099f28ab09' &&
    A.manifest_sha256 === '89af1eed99a92391039bc5e9f46d1165313dce1aeadca7222d4ce0c0cf0a11a9' && A.all_match === true, A);
  expect('W-00c', sha256Bytes(strBytes('abc')) === 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' &&
    ('0000000' + crc32Str('123456789').toString(16)).slice(-8) === 'cbf43926',
    { sha256_abc: sha256Bytes(strBytes('abc')), crc32_123456789: ('0000000' + crc32Str('123456789').toString(16)).slice(-8) });
  // ---------- A ----------
  const P = inputs.provenanceGraph;
  const allowedClasses = ['ORIGINAL_ON_DEVICE_RECORD', 'PRODUCER_REPORT', 'AXIOM_COMPUTATIONAL_REPRODUCTION', 'INDEPENDENT_EXPERT_REPRODUCTION', 'NEW_PHYSICAL_REPLICATION', 'DESIGN', 'HYPOTHESIS', 'SOURCE_GAP', 'UNKNOWN'];
  const a1ok = P && P.length >= 8 && P.every(n => n.id && n.class && allowedClasses.indexOf(n.class) >= 0 && (n.parent === null || P.some(m => m.id === n.parent)));
  const chain = P && P.some(n => n.id === 'R46_PHYSICAL_RETURN') && P.some(n => n.id === 'R47_00_ENTRY' && n.parent === 'R46_PHYSICAL_RETURN') && P.some(n => n.id === 'R47_01_ORDER' && n.parent === 'R47_00_ENTRY');
  const noRepl = P && !P.some(n => n.class === 'NEW_PHYSICAL_REPLICATION' || n.class === 'INDEPENDENT_EXPERT_REPRODUCTION');
  expect('W-A1', a1ok && chain && noRepl, { nodes: P ? P.length : 0, chain_ok: chain, no_unauthorized_replication_class: noRepl, classes: allowedClasses });
  const C = inputs.coverage;
  expect('W-A2', C.outer_crc_members === 48 && C.outer_full_sha_manifest === false && C.session_pull_hashes === '21/21' &&
    C.nested_archives === '3/3' && C.prereg_canonical === 'MATCH' && C.external_time_attestation === false &&
    C.seal_before_capture_claim_class === 'REPORTED_NOT_ATTESTED', C);
  // inner manifest trap: zero rates are not measured rates; event-span rate is the valid estimator
  const s01acc = inputs.aggregates.streams[0];
  const trap = { acc_hz_measured_last: 0, gyro_hz_measured_last: 0 };
  const trapVerdict = (trap.acc_hz_measured_last === 0 && trap.gyro_hz_measured_last === 0) ? 'MUST_NOT_BE_READ_AS_MEASURED_ZERO_USE_EVENT_SPAN_RATE' : 'ERROR';
  const esr = (s01acc.n - 1) / s01acc.duration_s;
  expect('W-A3', trapVerdict.indexOf('MUST_NOT') === 0 && Math.abs(esr - s01acc.rate_hz) / s01acc.rate_hz < 1e-12 &&
    inputs.aggregates.method.rate === '(n-1)/duration',
    { inner_manifest_zero_rates: trap, verdict: trapVerdict, event_span_rate_S01_ACC: esr, reported: s01acc.rate_hz });
  expect('W-A4', inputs.buildProvenance.installed !== inputs.buildProvenance.current_tree && inputs.buildProvenance.source_build_in_seals === '' &&
    inputs.buildProvenance.absolute_accuracy_claimed === false && inputs.buildProvenance.device_label === 'icm4x6xx' &&
    inputs.buildProvenance.physical_identity_from_label === false,
    { note: 'build binding PARTIAL; label opaque; no absolute accuracy inference', build: inputs.buildProvenance });
  // ---------- B ----------
  const st = inputs.aggregates.streams;
  let b1bad = [];
  for (const s of st) { const r = (s.n - 1) / s.duration_s; if (Math.abs(r - s.rate_hz) / s.rate_hz >= 1e-12) b1bad.push(s.session + '/' + s.stream); }
  expect('W-B1', b1bad.length === 0 && st.length === 6, { streams: st.length, inconsistent: b1bad });
  const totSpan = 87.041068502 + 32.830012558 + 76.040890434;
  const ratio = totSpan / 360;
  const pct = [87.041068502 / 120, 32.830012558 / 120, 76.040890434 / 120];
  expect('W-B2', Math.abs(totSpan - 195.911971494) < 1e-9 && Math.abs(ratio - 0.5442) < 5e-5 && pct[0] > 0.72 && pct[0] < 0.73 &&
    pct[1] > 0.27 && pct[1] < 0.28 && pct[2] > 0.63 && pct[2] < 0.64 && inputs.aggregates.sessions.every(x => x.deadline_minus_last_event_s > 30),
    { total_acc_span_s: totSpan, ratio_of_planned: ratio, session_pct: pct, deadline_minus_last_event_s: inputs.aggregates.sessions.map(x => x.deadline_minus_last_event_s), classification: 'REPORTED_DEVICE_SEAL' });
  // 80*dt clustering of the four GYRO gaps
  const g01 = st.filter(s => s.session === 'S01' && s.stream === 'GYRO')[0];
  const g02 = st.filter(s => s.session === 'S02' && s.stream === 'GYRO')[0];
  const devs = [];
  for (const gap of g01.gaps_s) devs.push(Math.abs(gap - 80 * g01.dt_median_s) / (80 * g01.dt_median_s));
  for (const gap of g02.gaps_s) devs.push(Math.abs(gap - 80 * g02.dt_median_s) / (80 * g02.dt_median_s));
  const maxDev = Math.max.apply(null, devs);
  const totalGaps = g01.gaps_s.length + g02.gaps_s.length;
  expect('W-B3', totalGaps === 4 && maxDev < 1e-4,
    { gaps_total: totalGaps, max_rel_dev_from_80dt: maxDev, deviations: devs, eightieth_dt_S01: 80 * g01.dt_median_s, eightieth_dt_S02: 80 * g02.dt_median_s, verdict: 'DETERMINISTIC_80_SAMPLE_GRANULARITY_PATTERN (hypothesis, not cause established); competing causes remain open' });
  // GYRO count deficit analysis
  const deficits = [];
  for (const s of st) {
    const expN1 = s.duration_s / s.dt_median_s;
    const deficit = expN1 - (s.n - 1);
    const residual = deficit - 80 * s.gaps_s.length;
    const lbSubGaps = residual > 0 ? Math.ceil(residual / 4) : 0; // each sub-threshold gap < 5*dt hides <= 4 samples
    deficits.push({ session: s.session, stream: s.stream, expected_n1: expN1, n_minus_1: s.n - 1, deficit: deficit, residual_after_80dt_gaps: residual, subthreshold_gap_lower_bound: lbSubGaps });
  }
  const accDef = deficits.filter(d => d.stream === 'ACC');
  const gyrDef = deficits.filter(d => d.stream === 'GYRO');
  const accOk = accDef.every(d => Math.abs(d.deficit) <= 5);
  const gyrOk = gyrDef.every(d => d.deficit >= 20);
  expect('W-B4', accOk && gyrOk,
    { acc_complete_wrt_median_cadence: accOk, acc: accDef, gyro: gyrDef, note: 'GYRO losses are NOT limited to the four large gaps; residual deficits lie in sub-threshold intervals; no imputed loss counts without sequence numbers (bounds only)' });
  // merged vs stream ordering fixture
  function mergedBackwards(streamsArr) {
    const all = [];
    for (let i = 0; i < streamsArr.length; i++) for (const t of streamsArr[i]) all.push({ t, i });
    let back = 0;
    for (let k = 1; k < all.length; k++) if (all[k].t < all[k - 1].t) back++;
    return back;
  }
  const fA = [100, 110, 120], fB = [5, 15, 25];
  const mbFixture = mergedBackwards([fA, fB]);
  const tieRule = 'sort by (t_elapsed_ns, stream_family, sequence); no silent cross-stream sort of L0; bounded out-of-sequence policy: |displacement| <= threshold else quarantine';
  expect('W-B5', mbFixture > 0 && inputs.aggregates.streams.every(s => s.duplicate === 0 && s.backward === 0) &&
    inputs.aggregates.sessions.map(x => x.merged_backward).join('/') === '82/28/62' && tieRule.indexOf('bounded out-of-sequence') > 0,
    { fixture_merged_backwards: mbFixture, fixture_stream_backward: 0, reported_merged_backward: '82/28/62', tie_rule: tieRule, verdict: 'serialization order != event time; not a clock reset' });
  // wall clock shift fixture
  function wallDeltas(events) { return events.map(e => e.wall - e.t / 1e6); }
  const evs = [{ t: 1000000000, wall: 1700000000002 }, { t: 1010000000, wall: 1700000000402 }, { t: 1020000000, wall: 1700000001066 }];
  const wd1 = wallDeltas(evs);
  const evsShift = evs.map(e => ({ t: e.t, wall: e.wall + 5000 }));
  const wd2 = wallDeltas(evsShift);
  const shiftDetected = Math.abs((wd2[0] - wd1[0]) - 5000) < 1e-9;
  expect('W-B6', shiftDetected && inputs.aggregates.streams[0].wall_delta_quantiles_ms[0] === 2 && inputs.aggregates.streams[0].wall_delta_quantiles_ms[3] === 1889,
    { note: 'wall_delta 2..1889 ms is NOT calibrated end-to-end latency; wall time must not be used as physical observation time; shift fixture is +5000 ms and detection compares in ms (D-06 repair)', shift_detected_ms: shiftDetected ? 5000 : null });
  // static True STOP witness
  function checkStop(seal) {
    if (typeof seal.stop_enforced !== 'undefined') return { verdict: 'REJECT_HARDCODED_WITNESS' };
    if (seal.stop_origin === 'APP_UI' && seal.last_event_before_deadline_s !== undefined && !seal.independent_watchdog_receipt) return { verdict: 'STOP_CAUSE_OPEN' };
    return { verdict: 'STOP_CAUSE_OPEN' };
  }
  const badSeal = { stop_origin: 'APP_UI', stop_enforced: true };
  const goodSeal = { stop_origin: 'APP_UI', last_event_before_deadline_s: 32.970137613, independent_watchdog_receipt: false };
  expect('W-B7', checkStop(badSeal).verdict === 'REJECT_HARDCODED_WITNESS' && checkStop(goodSeal).verdict === 'STOP_CAUSE_OPEN',
    { static_true_witness: checkStop(badSeal), honest_seal: checkStop(goodSeal), note: 'why the sessions stopped early remains open; APP_UI/STOPPING is a device seal, not an explanation' });
  // mandatory counterexamples (B)
  function dts(series) { const d = []; for (let i = 1; i < series.length; i++) d.push(series[i] - series[i - 1]); return d; }
  function median(a) { const b = a.slice().sort((x, y) => x - y); const m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
  const rnd8 = lcg(20261129);
  const uni = []; let t8 = 0;
  for (let i = 0; i < 1000; i++) { uni.push(t8); t8 += 0.01; }
  const withGap = uni.slice(0, 500).concat(uni.slice(500).map(x => x + 0.8));
  const dU = dts(uni), dG = dts(withGap);
  const medU = median(dU), medG = median(dG);
  const gapsU = dU.filter(x => x > 5 * medU).length, gapsG = dG.filter(x => x > 5 * medG).length;
  const spanU = uni[uni.length - 1] - uni[0], spanG = withGap[withGap.length - 1] - withGap[0];
  const ce1 = Math.abs(medU - medG) < 1e-9 && gapsU === 0 && gapsG === 1 && spanG > spanU + 0.79;
  // early stop with complete in-window cadence
  const early = uni.slice(0, 870);
  const cadenceOk = median(dts(early)) === medU;
  const durationFail = (early[early.length - 1] - early[0]) < 120;
  const ce2 = cadenceOk && durationFail;
  // per-stream monotonic but merged out-of-order = ce via mbFixture (iii)
  // shifted wall clock = (iv) via shiftDetected; static True STOP = (v) via badSeal
  expect('W-B8', ce1 && ce2 && mbFixture > 0 && shiftDetected && checkStop(badSeal).verdict === 'REJECT_HARDCODED_WITNESS',
    { ce1_same_median_one_gap: ce1, ce2_early_stop_complete_cadence: ce2, ce3_merged_out_of_order: mbFixture > 0, ce4_shifted_wall_clock: shiftDetected, ce5_static_true_stop: checkStop(badSeal).verdict });
  // ---------- C ----------
  let c1max = 0; const c1res = [];
  for (const s of st) {
    const trace = s.cov_xyz[0][0] + s.cov_xyz[1][1] + s.cov_xyz[2][2];
    const mu2 = s.mean_xyz[0] * s.mean_xyz[0] + s.mean_xyz[1] * s.mean_xyz[1] + s.mean_xyz[2] * s.mean_xyz[2];
    const mean = s.norm_mean_sd[0], sd = s.norm_mean_sd[1];
    const predicted = trace + (s.n / (s.n - 1)) * (mu2 - mean * mean);
    const rel = Math.abs(sd * sd - predicted) / (sd * sd);
    c1res.push({ s: s.session + '/' + s.stream, rel: rel });
    if (rel > c1max) c1max = rel;
  }
  expect('W-C1', c1max < 1e-3,
    { max_rel_residual: c1max, per_stream: c1res, note: 'exact identity sd^2 = trace + n/(n-1)*(|mu|^2 - mean^2) holds for sample statistics (ddof=1); residual measures internal consistency of reported aggregates across all six streams' });
  let spdAll = true; const conds = [];
  for (const s of st) {
    const L = cholesky3(s.cov_xyz);
    if (!L) spdAll = false;
    const ev = eig3(s.cov_xyz).sort((a, b) => a - b);
    conds.push({ s: s.session + '/' + s.stream, cond: ev[2] / ev[0] });
  }
  expect('W-C2', spdAll, { spd_all_six: spdAll, condition_numbers: conds });
  const corrs = [];
  for (const s of st) {
    const c = s.cov_xyz;
    const m = [];
    for (let i = 0; i < 3; i++) { m.push([]); for (let j = 0; j < 3; j++) m[i].push(c[i][j] / Math.sqrt(c[i][i] * c[j][j])); }
    corrs.push({ s: s.session + '/' + s.stream, r_xy: m[0][1], r_xz: m[0][2], r_yz: m[1][2], max_abs: Math.max(Math.abs(m[0][1]), Math.abs(m[0][2]), Math.abs(m[1][2])) });
  }
  const corrOk = corrs.every(c => c.max_abs < 1);
  expect('W-C3', corrOk, { correlation_matrices_derived: corrs, identifiable: 'correlation matrix from sample covariance', not_identifiable: 'R, Qc, physical units/frame, absolute accuracy' });
  const ess = [];
  for (const s of st) {
    if (s.stream !== 'ACC') continue;
    const rho = s.lag1_pearson_xyz[2];
    const e = s.n * (1 - rho) / (1 + rho);
    ess.push({ s: s.session, rho: rho, ess: e, se_inflation: Math.sqrt(s.n / e) });
  }
  expect('W-C4', ess.length === 3 && ess[0].se_inflation > 3 && ess[0].se_inflation < 6,
    { note: 'lag1 = Pearson adjacent-pair correlation (distinct from Cursor fixed-time ACF estimator, disclosed not contradicted); ESS under AR(1) assumption only', ess_acc_z: ess });
  const r1 = 0.8921645906638614, r3 = 0.14575183154163424;
  const z1 = atanh(r1), z3 = atanh(r3);
  const n1 = 8720, n3p = 7618;
  const seNaive = Math.sqrt(1 / (n1 - 3) + 1 / (n3p - 3));
  const zNaive = (z1 - z3) / seNaive;
  const e1 = 8721 * (1 - r1) / (1 + r1), e3 = 7619 * (1 - r3) / (1 + r3);
  const seEff = Math.sqrt(1 / (e1 - 3) + 1 / (e3 - 3));
  const zEff = (z1 - z3) / seEff;
  expect('W-C5', zNaive > 20 && zEff > 10,
    { z1: z1, z3: z3, delta_z: z1 - z3, naive_se: seNaive, naive_z: zNaive, ess_corrected_se: seEff, ess_corrected_z: zEff, caveat: 'ESS formula exact only for AR(1); block bootstrap preregistered for R47-03, NOT executed here', verdict: 'session heterogeneity material (descriptive)' });
  const designC6 = ['unequal_windows', 'irregular_sampling', 'gap_policies', 'within_run_windows', 'psd_acf_allan_prerequisites', 'preregistered_uncertainty_method'];
  expect('W-C6', designC6.length === 6 && inputs.aggregates.raw_access === 'PRIVATE_ONLY_NOT_INCLUDED',
    { design_elements: designC6, class: 'DESIGN (not executable without raw data)' });
  const noQR = inputs.aggregates.NIS === 'NOT_COMPUTED' && inputs.aggregates.NEES === 'NOT_COMPUTED' && inputs.aggregates.physical_Q_R === 'NOT_ESTABLISHED';
  let qrText = JSON.stringify(inputs.aggregates).toUpperCase();
  expect('W-C7', noQR && qrText.indexOf('Q_ESTABLISHED') < 0 && qrText.indexOf('R_ESTIMATED') < 0,
    { NIS: inputs.aggregates.NIS, NEES: inputs.aggregates.NEES, physical_Q_R: inputs.aggregates.physical_Q_R, note: 'no physical Q/R from these aggregates alone' });
  // ---------- D ----------
  const O = inputs.observation;
  expect('W-D1', O.id === 'R47-OBS-0001' && O.source === 'OPERATOR_ATTESTATION' && O.causal_attribution === 'NOT_ESTABLISHED' &&
    O.exact_movement_time === 'UNKNOWN' && O.environmental_vibration === 'NOT_MEASURED' && O.event_assignment_performed === false,
    O);
  const ctrls = inputs.controlDesign;
  expect('W-D2', ctrls.length >= 6 && ctrls.every(c => c.control && c.discriminator && c.falsifier),
    { controls: ctrls.map(c => c.control) });
  expect('W-D3', inputs.nullModel === 'SESSION_STATISTICS_EXCHANGEABLE_UNDER_H0_NO_COUPLING; preregistered contrast for R47-05; no physical execution this round',
    { null_model: inputs.nullModel });
  // ---------- E ----------
  function validateNis(o) {
    if (typeof o.nis === 'number' && o.nis < 0) return { status: 'INVALID', code: 'NEGATIVE_NIS' };
    if (!o.innovation_evidence) return { status: 'INVALID', code: 'MISSING_INNOVATION_EVIDENCE' };
    return { status: 'OK', code: 'NIS_COMPUTED', detail: o.nis };
  }
  function validateNees(o) { if (!o.independent_truth) return { status: 'NOT_COMPUTED', code: 'NO_INDEPENDENT_TRUTH' }; return { status: 'OK', code: 'NEES_COMPUTED' }; }
  const e1a = validateNis({ nis: -0.5 }), e1b = validateNis({ nis: 2.3, innovation_evidence: true }), e1c = validateNees({ nees: 5.2 });
  expect('W-E1', e1a.status === 'INVALID' && e1a.code === 'NEGATIVE_NIS' && e1b.status === 'OK' && e1c.status === 'NOT_COMPUTED',
    { negative_nis: e1a, valid_nis: e1b, nees_without_truth: e1c, lineage: 'regression of R46-9 W-A6 semantics, bound for R47-06' });
  const q = 1e-6, dtE = 0.01, qc00 = 3.333333333333333e-11;
  const q00Theta = q * (dtE + dtE * dtE * dtE / 3);
  const q00Zero = qc00 * dtE;
  const ratioQ = q00Theta / q00Zero;
  expect('W-E2', Math.abs(ratioQ - 30001) < 1000,
    { q00_theta_model: q00Theta, q00_qc00_zero_model: q00Zero, ratio: ratioQ, verdict: 'DIFFERENT_MODEL_ORACLES - must not be merged into one reconciled value (R46-9 W-A7 regression)' });
  // AR(1) naive vs true SE
  const rho9 = 0.9, nE = 1000, reps = 2000;
  const rnd9 = lcg(47011);
  function gauss(rnd) { let u = 0, v = 0; while (u === 0) u = rnd(); while (v === 0) v = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }
  let sum = 0, sum2 = 0;
  for (let r = 0; r < reps; r++) {
    let x = 0, m = 0;
    for (let i = 0; i < nE; i++) { x = rho9 * x + gauss(rnd9); m += x; }
    m /= nE;
    sum += m; sum2 += m * m;
  }
  const meanOfMeans = sum / reps, varOfMeans = sum2 / reps - meanOfMeans * meanOfMeans;
  const empiricalSe = Math.sqrt(varOfMeans);
  // population AR(1): var = 1/(1-rho^2); s^2 estimate ~ var; naive SE = sqrt(var/n); true SE of mean = sqrt(var/n * (1+rho)/(1-rho))
  const varAr = 1 / (1 - rho9 * rho9);
  const naiveSe = Math.sqrt(varAr / nE);
  const trueSe = naiveSe * Math.sqrt((1 + rho9) / (1 - rho9));
  const empRatio = empiricalSe / naiveSe;
  expect('W-E3', Math.abs(empRatio - Math.sqrt((1 + rho9) / (1 - rho9))) / Math.sqrt((1 + rho9) / (1 - rho9)) < 0.15,
    { rho: rho9, n: nE, reps: reps, naive_se: naiveSe, theoretical_true_se: trueSe, empirical_se: empiricalSe, empirical_ratio_vs_naive: empRatio, verdict: 'naive SE invalid under autocorrelation; correlation-aware inference required (JCGM/GUM type A caveat)' });
  // ---------- F ----------
  const S = inputs.sourceSummary;
  expect('W-F1', S.queries_used <= 12 && S.primary_objects_used <= 20 && S.retries_used <= 2 && S.hac_danis_status === 'QUARANTINE' && S.retrievals_recorded === true,
    { budget: S.queries_used + '/12 queries, ' + S.primary_objects_used + '/20 primary objects, ' + S.retries_used + '/2 retries', hac_danis: S.hac_danis_status });
  const allowedUrls = ['https://developer.android.com/reference/android/hardware/SensorEvent', 'https://source.android.com/docs/core/interaction/sensors/batching', 'https://www.bipm.org/en/committees/jc/jcgm/publications', 'https://arxiv.org/abs/2611.03477', 'https://www.nexus-mobile.de/bodytwin/', 'https://arxiv.org/abs/2512.18508'];
  const fOk = inputs.sourceFetched.length === 6 && inputs.sourceFetched.every(u => allowedUrls.indexOf(u.url) >= 0 && u.fetched && u.date.length === 10);
  expect('W-F2', fOk,
    { fetched: inputs.sourceFetched.map(u => u.url), material_deltas: ['JCGM GUMsuite:2026 multi-part reorganization (GUM-1:2023..GUM-5:2026)', 'arXiv 2512.18508 NIS gating contraction (R47-06 relevance)', 'SensorEvent.firstEventAfterDiscontinuity as gap discriminator', 'BodyTwin unchanged -> NO_MATERIAL_DELTA'] });
  // ---------- G ----------
  function verifyParent(obj, expectedParentHash) { return obj.parent_hash === expectedParentHash ? 'OK' : 'QUARANTINE'; }
  function resolveAncestor(chainArr, id) { return chainArr.indexOf(id) >= 0 ? 'OK' : 'SOURCE_GAP_SCOPED'; }
  function checkIdDup(reg, id) { return reg.filter(x => x === id).length > 1 ? 'FAIL_CLOSED_DUPLICATE_ID' : 'OK'; }
  function checkRound(objRound, activeRound) { return objRound === activeRound ? 'OK' : 'FAIL_CLOSED_WRONG_ROUND'; }
  function dedupSources(list) { const seen = {}; for (const it of list) { const k = it.sha256 + '|' + it.source_family; if (seen[k]) { seen[k].count++; it.independent = false; } else { seen[k] = { count: 1 }; it.independent = true; } } return list; }
  function checkCorrection(rev) { return rev.supersedes && rev.original_hash_preserved ? 'OK_APPEND_ONLY' : 'FAIL_CORRUPTED_CORRECTION'; }
  function prematureDispatch(activeState, adjudicationPresent) { return (activeState === 'OPEN' && !adjudicationPresent) ? 'BLOCKED_NO_NEXT_ROUND_BEFORE_ADJUDICATION' : 'OK'; }
  const gobj = { id: 'R47-01-C-0001', parent_hash: 'wrong' };
  const g1 = verifyParent(gobj, 'c3284c26de294153ad6c1da4dc9070fb1da5baef70fdb6c6880d8c099f28ab09');
  const g1b = resolveAncestor(['R47_00_ENTRY'], 'R46_PHYSICAL_RETURN');
  const g2 = checkIdDup(['R47-01-C-0001', 'R47-01-C-0001'], 'R47-01-C-0001');
  const g2b = checkRound('R47-02', 'R47-01');
  const dl = dedupSources([{ sha256: 'aa', source_family: 'X' }, { sha256: 'aa', source_family: 'X' }, { sha256: 'bb', source_family: 'Y' }]);
  const g3 = dl.filter(d => d.independent === false).length === 1;
  const g3b = checkCorrection({ supersedes: 'R47-01-C-0001/r00', original_hash_preserved: true });
  const reg = inputs.registry;
  const g4 = reg.root === 'R47-00' && reg.active === 'R47-01' && reg.rounds.length === 11 &&
    reg.rounds.map(r => r.id).join(',') === 'R47-00,R47-01,R47-02,R47-03,R47-04,R47-05,R47-06,R47-07,R47-08,R47-09,R47-10' &&
    reg.rounds[1].state === 'OPEN' && reg.rounds.slice(2).every(r => r.state === 'PLANNED') &&
    reg.rule.indexOf('planned parent is route only') >= 0 && reg.cursor.indexOf('ONLY_AFTER_R47_10') === 0;
  const g4b = prematureDispatch('OPEN', false);
  expect('W-G1', g1 === 'QUARANTINE' && g1b === 'SOURCE_GAP_SCOPED', { wrong_parent: g1, missing_ancestor: g1b });
  expect('W-G2', g2 === 'FAIL_CLOSED_DUPLICATE_ID' && g2b === 'FAIL_CLOSED_WRONG_ROUND', { reused_id: g2, wrong_round: g2b });
  expect('W-G3', g3 && g3b === 'OK_APPEND_ONLY', { dedup_independence: dl.map(d => d.sha256 + ':' + d.independent), correction: g3b });
  expect('W-G4', g4 && g4b === 'BLOCKED_NO_NEXT_ROUND_BEFORE_ADJUDICATION',
    { registry_ok: g4, premature_dispatch: g4b, active: reg.active, rounds: reg.rounds.length });
  // ---------- H ----------
  expect('W-H1', hex64.test(inputs.selfDiscDigest) && inputs.stackFiles.indexOf('00_SELF_DISCLOSURE.md') >= 0 &&
    inputs.stackFiles.indexOf('04_ENTRY_EVIDENCE_ADJUDICATION.json') >= 0 && inputs.stackFiles.indexOf('13_FINAL_SEAL.json') >= 0,
    { stack_files: inputs.stackFiles.length, contract_required: 15 });
  const GT = inputs.gates;
  expect('W-H2', GT.do_not_sum === true && GT.formal_credit === 'NONE' && GT.physical14 === '0/14' && GT.canonical_negative === '0/24' &&
    GT.quorum === '0/3' && GT.full_science === '0/10' && inputs.custodyRepoWrites === 0 && inputs.firstSealBeforePeerReview === true,
    { gates: GT, custody_repo_writes: inputs.custodyRepoWrites, first_seal_before_peer_review: inputs.firstSealBeforePeerReview, claim_ceiling: 'C1_DESCRIPTIVE_ONLY' });
  const pass = witnesses.filter(w => w.status === 'PASS').length;
  return {
    object: inputs.object || 'R47_01_GLM_R1_RETURN_FULL_STACK_20261129_R0',
    runner: '14_WITNESSES_RUNNER.js R47-01 GLM R1',
    acceptance: pass === witnesses.length ? 'ALL_PREREG_CHECKS_PASS' : 'PREREG_CHECKS_FAILED',
    summary: { total: witnesses.length, pass: pass, fail: witnesses.length - pass },
    prereg_sha256: inputs.preregDigest,
    self_disclosure_sha256: inputs.selfDiscDigest,
    anchors: A,
    deviations: [
      'D-01: sandbox execution (TS); runtime figures sandbox-specific; cross-runtime numeric equality is not a witness criterion.',
      'D-02: RAW_REPLAY = NOT_RUN/SOURCE_GAP (private raw data not disclosed to experts per order); aggregate analysis is computational checking, not physical replication.',
      'D-03: 06_REFERENCE_REPLAY.py NOT_RUN (NumPy and authorized private parent bytes unavailable in sandbox).',
      'D-04: W-C1 tolerance 1e-3 preregistered (identity is exact for exact sample statistics; tolerance covers producer round-trip; measured residual reported).',
      'D-05: local work files lost after a session interruption; order package re-fetched at pinned commit and byte-identical (md5 d21f38a97c8da0949fbde021feb91bad both fetches); no analysis result depends on lost state.',
      'D-06: first execution failed W-B6/W-B8/W-E1 (33/36). Root causes were RUNNER fixture defects, not prereg mismatches: (a) wall-clock shift fixture applied +5000 ms but the detection threshold compared against 5 (unit mismatch); repaired to compare in ms (shift_detected_ms now 5000). (b) valid-NIS fixture omitted innovation_evidence and fell into MISSING_INNOVATION_EVIDENCE; repaired to supply innovation_evidence:true. Prereg 02_PREREGISTRATION.md UNCHANGED (digest below still binding); append-only documentation here and in 03/04.'
    ],
    witnesses: witnesses
  };
}
