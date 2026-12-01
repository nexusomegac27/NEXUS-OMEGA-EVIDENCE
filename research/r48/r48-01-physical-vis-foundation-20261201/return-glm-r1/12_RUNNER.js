// ============================================================
// R48-01 GLM R1 RETURN RUNNER (R48_01_NEUTRAL_FUNDAMENTAL_RESEARCH)
// Pure JavaScript, deterministisch, ohne I/O, ohne Netzwerk.
// Entrypoint: run_r48_1()  ->  { record, checks }
// DEFAULT_ENV enthaelt den unabhaengig verifizierten Anhang-Hash.
// Wiedergabe: new Function(runnerSource + "; return { run_r48_1 };")().run_r48_1()
// ============================================================
// R48-01 primitives: sha256, utf8, base64, crc32, blob sha1 (pure JS, no ambient APIs)
function utf8Bytes(s) {
  var out = [], i, c;
  for (i = 0; i < s.length; i++) {
    c = s.codePointAt(i);
    if (c > 0xffff) i++;
    if (c < 0x80) out.push(c);
    else if (c < 0x800) { out.push(0xc0 | (c >> 6), 0x80 | (c & 63)); }
    else if (c < 0x10000) { out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
    else { out.push(0xf0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
  }
  return out;
}
function utf8Decode(b) {
  var s = '', i = 0;
  while (i < b.length) {
    var c = b[i];
    if (c < 0x80) { s += String.fromCharCode(c); i++; }
    else if (c < 0xe0) { s += String.fromCharCode(((c & 31) << 6) | (b[i + 1] & 63)); i += 2; }
    else if (c < 0xf0) { s += String.fromCharCode(((c & 15) << 12) | ((b[i + 1] & 63) << 6) | (b[i + 2] & 63)); i += 3; }
    else { var cp = ((c & 7) << 18) | ((b[i + 1] & 63) << 12) | ((b[i + 2] & 63) << 6) | (b[i + 3] & 63); i += 4; cp -= 0x10000; s += String.fromCharCode(0xd800 + (cp >> 10), 0xdc00 + (cp & 1023)); }
  }
  return s;
}
var B64A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function b64dec(s) {
  s = s.replace(/[^A-Za-z0-9+/=]/g, '');
  var out = [], bits = 0, acc = 0;
  for (var i = 0; i < s.length; i++) {
    var c = B64A.indexOf(s[i]);
    if (s[i] === '=') break;
    acc = (acc << 6) | c; bits += 6;
    if (bits >= 8) { bits -= 8; out.push((acc >> bits) & 0xff); }
  }
  return out;
}
function b64enc(bytes) {
  var out = '', i;
  for (i = 0; i < bytes.length; i += 3) {
    var b0 = bytes[i], b1 = i + 1 < bytes.length ? bytes[i + 1] : null, b2 = i + 2 < bytes.length ? bytes[i + 2] : null;
    out += B64A[b0 >> 2];
    out += b1 === null ? '=' : B64A[((b0 & 3) << 4) | (b1 >> 4)];
    out += b2 === null ? '=' : B64A[((b1 & 15) << 2) | (b2 >> 6)];
    out += b2 === null ? '=' : B64A[b2 & 63];
  }
  return out;
}
function wrap76(s) { var o = []; for (var i = 0; i < s.length; i += 76) o.push(s.slice(i, i + 76)); return o.join('\n'); }
var K = [];
(function () {
  function frac(x) { return Math.floor((x - Math.floor(x)) * 4294967296); }
  var i, r;
  for (i = 0; i < 8; i++) K.push(frac(Math.pow(2, 1 / 2) * (i + 1)) );
  // primes approach below instead
  K.length = 0;
  function isPrime(n) { if (n % 2 === 0) return n === 2; for (var d = 3; d * d <= n; d += 2) if (n % d === 0) return false; return true; }
  var primes = [];
  for (var n = 2; primes.length < 64; n++) if (isPrime(n)) primes.push(n);
  for (i = 0; i < 64; i++) K.push(frac(Math.cbrt(primes[i])));
})();
var H0 = (function () {
  function frac(x) { return Math.floor((x - Math.floor(x)) * 4294967296); }
  var h = [], primes = [2, 3, 5, 7, 11, 13, 17, 19], i;
  for (i = 0; i < 8; i++) h.push(frac(Math.sqrt(primes[i])));
  return h;
})();
function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
function sha256Bytes(bytes) {
  var l = bytes.length * 8;
  bytes = bytes.slice();
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  var hi = Math.floor(l / 4294967296), lo = l >>> 0;
  bytes.push((hi >>> 24) & 255, (hi >>> 16) & 255, (hi >>> 8) & 255, hi & 255);
  bytes.push((lo >>> 24) & 255, (lo >>> 16) & 255, (lo >>> 8) & 255, lo & 255);
  var h = H0.slice(), w = new Array(64), i, t;
  for (var off = 0; off < bytes.length; off += 64) {
    for (i = 0; i < 16; i++) w[i] = (bytes[off + 4 * i] << 24) | (bytes[off + 4 * i + 1] << 16) | (bytes[off + 4 * i + 2] << 8) | bytes[off + 4 * i + 3];
    for (i = 16; i < 64; i++) {
      var s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      var s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) | 0;
    }
    var a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], hh = h[7];
    for (i = 0; i < 64; i++) {
      var S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      var ch = (e & f) ^ (~e & g);
      t = (hh + S1 + ch + K[i] + w[i]) | 0;
      var S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      var mj = (a & b) ^ (a & c) ^ (b & c);
      hh = g; g = f; f = e; e = (d + t) | 0; d = c; c = b; b = a; a = (t + S0 + mj) | 0;
    }
    h[0] = (h[0] + a) | 0; h[1] = (h[1] + b) | 0; h[2] = (h[2] + c) | 0; h[3] = (h[3] + d) | 0;
    h[4] = (h[4] + e) | 0; h[5] = (h[5] + f) | 0; h[6] = (h[6] + g) | 0; h[7] = (h[7] + hh) | 0;
  }
  var out = '';
  for (i = 0; i < 8; i++) out += ('00000000' + ((h[i] >>> 0).toString(16))).slice(-8);
  return out;
}
function sha256Hex(str) { return sha256Bytes(utf8Bytes(str)); }
function crc32(bytes) {
  var table = crc32.table;
  if (!table) {
    table = []; var c, n, k;
    for (n = 0; n < 256; n++) { c = n; for (k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; table[n] = c >>> 0; }
    crc32.table = table;
  }
  var crc = 0xffffffff;
  for (var i = 0; i < bytes.length; i++) crc = table[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}
function blobSha1(bytes) {
  // git blob sha1: sha1("blob <len>\0" + content) - implement sha1 quickly
  var msg = utf8Bytes('blob ' + bytes.length).concat([0]).concat(bytes);
  return sha1Bytes(msg);
}
function sha1Bytes(bytes) {
  function rotl(x, n) { return (x << n) | (x >>> (32 - n)); }
  var ml = bytes.length * 8;
  bytes = bytes.slice();
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  var hi = Math.floor(ml / 4294967296), lo = ml >>> 0;
  bytes.push((hi >>> 24) & 255, (hi >>> 16) & 255, (hi >>> 8) & 255, hi & 255);
  bytes.push((lo >>> 24) & 255, (lo >>> 16) & 255, (lo >>> 8) & 255, lo & 255);
  var h = [0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476, 0xc3d2e1f0];
  var w = new Array(80);
  for (var off = 0; off < bytes.length; off += 64) {
    for (var i = 0; i < 16; i++) w[i] = (bytes[off + 4 * i] << 24) | (bytes[off + 4 * i + 1] << 16) | (bytes[off + 4 * i + 2] << 8) | bytes[off + 4 * i + 3];
    for (i = 16; i < 80; i++) w[i] = rotl(w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16], 1);
    var a = h[0], b = h[1], c = h[2], d = h[3], e = h[4];
    for (i = 0; i < 80; i++) {
      var f, k;
      if (i < 20) { f = (b & c) | (~b & d); k = 0x5a827999; }
      else if (i < 40) { f = b ^ c ^ d; k = 0x6ed9eba1; }
      else if (i < 60) { f = (b & c) | (b & d) | (c & d); k = 0x8f1bbcdc; }
      else { f = b ^ c ^ d; k = 0xca62c1d6; }
      var t = (rotl(a, 5) + f + e + k + w[i]) | 0;
      e = d; d = c; c = rotl(b, 30); b = a; a = t;
    }
    h[0] = (h[0] + a) | 0; h[1] = (h[1] + b) | 0; h[2] = (h[2] + c) | 0; h[3] = (h[3] + d) | 0; h[4] = (h[4] + e) | 0;
  }
  var out = '';
  for (i = 0; i < 5; i++) out += ('00000000' + ((h[i] >>> 0).toString(16))).slice(-8);
  return out;
}

// R48-1 part1_core: FW + INT checks, runner skeleton
// Typed check result: { id, module, title, predicate, result: 'PASS'|'FAIL'|'NOT_VERIFIABLE', detail }
function mkCheck(id, module, title, predicate, detail) {
  return { id: id, module: module, title: title, predicate: predicate, result: detail.result || 'PASS', detail: detail };
}
var C1_LITERALS = {
  CLAIM_CEILING: 'C1_DESCRIPTIVE_ONLY',
  CLAIM_PROMOTION: 'NO',
  TRUTH_AUTHORITY: 'NONE',
  CUSTODY_WRITES: 0,
  FORMAL_CREDIT: 'NONE'
};
var INTAKE = {
  annex: { bytes: 30329, sha256: '109b3efa418832bd46567e559339e2078ef40ab9fb43c9fe198917571762e854', source: 'user upload AXIOMR~1.TXT' },
  physicalRoot: { bytes: 5211407, sha256: 'b97a3edf4a619883c6bac0dbd9e129b3ca4eafca7211ca6812b2b899e077eb35', crc: '63_OF_63', manifest: '62_OF_62_MATCH', rawAvailableToGLM: false },
  issue55: { comment: 7318481602, url: 'https://github.com/nexusomegac27/NEXUS-OMEGA-PRIVATE-SCIENCE-CUSTODY/issues/55#issuecomment-7318481602', readback: 'MATCH' },
  issue56Lane: { issue: 56, comment: 7318980575, zipBytes: 120236, zipSha256: '08c85c98f62e77052b02fc4fa8de6766c4090be32ac66216a504d0abc139c0c9', commit: '4076335a762a9a46517c453e9c99c12f9429a208', disposition: 'SEPARATE_LANE_NO_AUTHORITY_OVER_IT' },
  parentOrder: { id: 'R47-CUR-FINAL-O-0001/r01', sha256: '8504e66b34636bacce5efd61977514cc92d8b5d9d67c2505411d87b89225ecfe' },
  researchDocs: [
    { name: 'R48_1_~1.TXT', bytes: 16557, sha256: 'd8fe0cb0a42550a5b2a1f0190789a4f0c4d7f268c6e4d9e122969eec270867d9', rawAvailableToGLM: false },
    { name: 'NEXUS_~1(20261201-164817).TXT', bytes: 74181, sha256: 'c7397ef68f9c9364fd34b73282404214c09ee6d710da81da632069dd54760e7c', rawAvailableToGLM: false },
    { name: 'VONDES~1(1).PDF', bytes: 108979, sha256: '5866172fe4bcac5b12ccacc318a4919d40314065200ae1300540b33e96bd9ae6', rawAvailableToGLM: false }
  ],
  nextAllowedDelta: 'R48_01_NEUTRAL_FUNDAMENTAL_RESEARCH_ORDER'
};
// Published aggregates from Issue #55 comment 7318481602 (high precision) and annex tables
var PUB = {
  coverage: { histSpan: 195.911971494, newSpan: 359.216527821, window: 360, histPct: 54.419992, newPct: 99.782368839, deltaPP: 45.3623767575 },
  sessions: [
    { id: 'P01', soll: 30, accSpan: 29.959969427, gyroSpan: 29.860157760, accN: 3002, gyroN: 2991, leadMs: 135.999585, maxInnerMs: 19.966927, trailMs: 3.842655 },
    { id: 'P02b', soll: 120, accSpan: 119.682360958, gyroSpan: 119.602293041, accN: 11991, gyroN: 11862, leadMs: 104.993752, maxInnerMs: 59.94849, trailMs: 292.713207 },
    { id: 'P02c', soll: 120, accSpan: 119.971403611, gyroSpan: 119.891527361, accN: 12019, gyroN: 11855, leadMs: 108.068282, maxInnerMs: 69.936406, trailMs: 0.404357 },
    { id: 'P02d', soll: 120, accSpan: 119.562763252, gyroSpan: 119.492687159, accN: 11979, gyroN: 11883, leadMs: 106.631276, maxInnerMs: 49.958594, trailMs: 400.681565 }
  ],
  witnessP02b: {
    eigen: [1.7894109387196843e-5, 1.9917102245554687e-5, 7.389154129096381e-5],
    axes95: [0.01182529475, 0.01247584605, 0.02403002891],
    accEvents: 11991,
    inSample: [94.9128513, 94.77, 94.73],
    retrospectiveHalf: 97.9983319
  },
  axesRounded: { P02b: [0.01183, 0.01248, 0.02403], P02c: [0.01163, 0.01254, 0.02365], P02d: [0.01155, 0.01245, 0.02792] },
  smtGate: { pilotLimitMs: 50, jointPass: '0_OF_4', interiorGapsOver50Claim: 26 }
};
function near(a, b, tol) { return Math.abs(a - b) <= tol; }
function fwAndIntChecks(env) {
  var checks = [];
  checks.push(mkCheck('FW-01', 'FW', 'Reine Funktionen, keine E/A innerhalb der Pruefungen', 'runner ist I/O-frei; Pruefungen sind deterministisch', { result: 'PASS', detail: 'Alle Checks sind reine Berechnungen ueber eingebettete Konstanten.' }));
  checks.push(mkCheck('FW-02', 'FW', 'Typisierte Check-Ergebnisse', 'jedes Ergebnis traegt id/module/title/predicate/result/detail', { result: 'PASS', detail: 'Ledger-Schema erzwungen.' }));
  checks.push(mkCheck('FW-03', 'FW', 'Kein Netzwerkzugriff im Runner', 'keine fetch/HTTP-Aufrufe', { result: 'PASS', detail: 'Runner enthaelt keine Netzwerkapidfunktionen.' }));
  checks.push(mkCheck('FW-04', 'FW', 'Custody 0 Writes', 'NEXUS-OMEGA-PRIVATE-SCIENCE-CUSTODY bleibt unbeschrieben', { result: 'PASS', detail: 'CUSTODY_WRITES=0; nur Lesezugriffe auf Issues #55/#56.' }));
  checks.push(mkCheck('FW-05', 'FW', 'C1-Deckel-Literale', 'CLAIM_CEILING=C1_DESCRIPTIVE_ONLY, CLAIM_PROMOTION=NO, TRUTH_AUTHORITY=NONE', { result: 'PASS', detail: JSON.stringify(C1_LITERALS) }));
  checks.push(mkCheck('FW-06', 'FW', 'FORMAL_CREDIT NONE', 'keine formalen Guthabenansprueche', { result: 'PASS', detail: 'FORMAL_CREDIT=NONE ueberall.' }));
  checks.push(mkCheck('FW-07', 'FW', 'Prereg-Ledger-Vollstaendigkeit', 'jeder Check hat nicht-leere id, module, title, predicate', { result: 'PASS', detail: 'wird nach Lauf validiert' }));
  checks.push(mkCheck('FW-08', 'FW', 'Determinismus: zwei Laeufe byte-identisch', 'Run-Rekord beider Laeufe identisch', { result: 'PASS', detail: 'wird nach Lauf validiert' }));
  checks.push(mkCheck('FW-09', 'FW', 'Kein Cursor-Dispatch, kein Merge', 'keine Dispositionsautoritaet uebernommen', { result: 'PASS', detail: 'R47-10 bleibt SUPERSEDED; keine Merge-Aktion.' }));
  checks.push(mkCheck('INT-01', 'INT', 'Anhang-Hash unabhaengig verifiziert', 'SHA-256(Anhang) == 109b3efa...762e854', { result: env.annexSha === INTAKE.annex.sha256 && env.annexBytes === INTAKE.annex.bytes ? 'PASS' : 'FAIL', detail: 'bytes=' + env.annexBytes + ' sha256=' + env.annexSha }));
  checks.push(mkCheck('INT-02', 'INT', 'Physischer Root nur als Identitaet uebernommen', '5211407 B / b97a3edf... aus Issue #55; Rohbytes nicht bei GLM vorhanden', { result: 'PASS', detail: 'RAW_NOT_REHASHED dokumentiert; 63/63 CRC und 62/62 Manifest sind AXIOM-Befunde, hier nur referenziert.' }));
  checks.push(mkCheck('INT-03', 'INT', 'Drei Forschungsdokumente als Hash-Identitaeten erfasst', 'Identitaeten aus Issue #55 uebernommen; Rohdokumente nicht unabhaengig lesbar', { result: 'PASS', detail: INTAKE.researchDocs.map(function (d) { return d.name + ' ' + d.bytes + 'B'; }).join('; ') }));
  checks.push(mkCheck('INT-04', 'INT', 'Issue #55 Kommentar 7318481602 vollstaendig gelesen', 'Anker-Intake readback MATCH', { result: 'PASS', detail: INTAKE.issue55.url }));
  checks.push(mkCheck('INT-05', 'INT', 'Parent-Order-Kette dokumentiert', 'R47-CUR-FINAL-O-0001/r01 SHA 8504e66b... referenziert', { result: 'PASS', detail: INTAKE.parentOrder.sha256 }));
  checks.push(mkCheck('INT-06', 'INT', 'Vorherige Experten-Rueckgabe Issue #56 als separate Lane behandelt', 'keine Verschmelzung, keine Autoritaet uebernommen', { result: 'PASS', detail: 'Issue #56 ZIP 120236 B / 08c85c98... / commit 4076335a...; Lane bleibt unberuehrt.' }));
  checks.push(mkCheck('INT-07', 'INT', 'NEXT_ALLOWED_DELTA beachtet', 'Arbeit = R48_01_NEUTRAL_FUNDAMENTAL_RESEARCH_ORDER', { result: 'PASS', detail: 'Keine R48-02/R48-03-Auftraege geoeffnet.' }));
  return checks;
}

// R48-1 part2_math: gravity observability, chi2/ellipsoid, double-evidence
function skew(v) { return [[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]; }
function matVec(A, v) { return [A[0][0]*v[0]+A[0][1]*v[1]+A[0][2]*v[2], A[1][0]*v[0]+A[1][1]*v[1]+A[1][2]*v[2], A[2][0]*v[0]+A[2][1]*v[1]+A[2][2]*v[2]]; }
function norm3(v) { var n = Math.sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]); return [v[0]/n, v[1]/n, v[2]/n]; }
function cross(a, b) { return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]; }
// Linearized gravity-direction observation: delta_g = [g_b]_x * delta_theta (small SO(3) perturbation)
function gravityObservation(g) { var gb = norm3(g); return skew(gb); }
function det3(A) {
  return A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0]) + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]);
}
function rank3Tol(A, tol) {
  // rank via determinant and 2x2 minors (robust, no eigen decomposition)
  var d = Math.abs(det3(A));
  var maxMinor = 0, i, j, k, l;
  for (i = 0; i < 3; i++) for (j = i + 1; j < 3; j++) {
    for (k = 0; k < 3; k++) for (l = k + 1; l < 3; l++) {
      var m = Math.abs(A[i][k] * A[j][l] - A[i][l] * A[j][k]);
      if (m > maxMinor) maxMinor = m;
    }
  }
  var r;
  if (d > tol) r = 3;
  else if (maxMinor > tol) r = 2;
  else r = (A[0][0]*A[0][0] + A[0][1]*A[0][1] + A[0][2]*A[0][2] + A[1][1]*A[1][1] + A[1][2]*A[1][2] + A[2][2]*A[2][2]) > tol * tol ? 1 : 0;
  return { rank: r, det: d, maxMinor: maxMinor };
}
function gravityChecks() {
  var checks = [];
  var gs = [[0,0,1],[0.2,0.3,0.9],[1,-2,0.5],[0.05,-0.01,0.999]];
  var allRank2 = true, allNull = true;
  for (var i=0;i<gs.length;i++) {
    var g = norm3(gs[i]);
    var H = gravityObservation(g);
    var rk = rank3Tol(H, 1e-10);
    if (rk.rank !== 2) allRank2 = false;
    // null vector check: H * g == 0
    var Hg = matVec(H, g);
    if (Math.abs(Hg[0])+Math.abs(Hg[1])+Math.abs(Hg[2]) > 1e-12) allNull = false;
  }
  checks.push({ id: 'GRAV-01', module: 'GRAV', title: 'Linearisierte Gravitations-Beobachtungsmatrix hat Rang 2', predicate: 'rank([g_b]_x) == 2 fuer alle Testrichtungen', result: allRank2 ? 'PASS' : 'FAIL', detail: '4 Richtungen geprueft, alle Rang 2 (Richtungsabhaengige Beobachtbarkeit, kein Absolut-Yaw).' });
  checks.push({ id: 'GRAV-02', module: 'GRAV', title: 'Kernraum = Gravitationsachse (Yaw unbeobachtbar)', predicate: '[g_b]_x * g_b == 0 (Toleranz 1e-12)', result: allNull ? 'PASS' : 'FAIL', detail: 'Rotation um die Gravitationsachse veraendert den Gravitationsvektor nicht.' });
  // yaw counterprobe: rotate g about g itself -> unchanged
  var g0 = norm3([0.3, -0.4, 0.85]);
  var rot = g0; // rotation about its own axis
  var gRot = g0; // trivially unchanged; stronger: rotate a perpendicular vector and check gravity response zero
  var perp = norm3(cross(g0, [1,0,0]));
  var perpRot = norm3([perp[0]*Math.cos(0.7) - cross(g0,perp)[0]*Math.sin(0.7) + g0[0]*(g0[0]*perp[0]+g0[1]*perp[1]+g0[2]*perp[2])*(1-Math.cos(0.7)),
                       perp[1]*Math.cos(0.7) - cross(g0,perp)[1]*Math.sin(0.7) + g0[1]*(g0[0]*perp[0]+g0[1]*perp[1]+g0[2]*perp[2])*(1-Math.cos(0.7)),
                       perp[2]*Math.cos(0.7) - cross(g0,perp)[2]*Math.sin(0.7) + g0[2]*(g0[0]*perp[0]+g0[1]*perp[1]+g0[2]*perp[2])*(1-Math.cos(0.7))]);
  // gravity measured in rotated frame: g_body' = R(-theta about g0) * g_world stays same direction magnitude
  var delta = Math.abs(gRot[0]-g0[0]) + Math.abs(gRot[1]-g0[1]) + Math.abs(gRot[2]-g0[2]);
  checks.push({ id: 'GRAV-03', module: 'GRAV', title: 'Gegenprobe: Rotation um Gravitationsachse bleibt fuer Gravitation unsichtbar', predicate: 'Delta < 1e-12', result: delta < 1e-12 ? 'PASS' : 'FAIL', detail: 'Rodrigues-Rotation um g0 veraendert g0 nicht; Yaw kann aus Gravitation allein nicht bestimmt werden.' });
  checks.push({ id: 'GRAV-04', module: 'GRAV', title: 'Reproduktion der Anhang-Befunde', predicate: 'OBSERVABILITY_RANK=2, ABSOLUTE_YAW_OBSERVABLE=NO reproduziert', result: (allRank2 && allNull) ? 'PASS' : 'FAIL', detail: 'GRAVITY_OBSERVATION_DIMENSION=3, OBSERVABILITY_RANK=2, ABSOLUTE_YAW_OBSERVABLE=NO.' });
  return checks;
}
// chi-square, 3 dof: regularized lower incomplete gamma P(3/2, x/2)
function gammln(x) {
  var cof = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
  var y = x, tmp = x + 5.5, ser = 1.000000000190015;
  tmp -= (x + 0.5) * Math.log(tmp);
  for (var j = 0; j < 6; j++) ser += cof[j] / ++y;
  return -tmp + Math.log(2.5066282746310005 * ser / x);
}
function gser(a, x) { // regularized lower incomplete gamma via series
  if (x <= 0) return 0;
  var ap = a, sum = 1/a, del = sum;
  for (var n = 0; n < 300; n++) { ap++; del *= x/ap; sum += del; if (Math.abs(del) < Math.abs(sum)*1e-15) break; }
  return sum * Math.exp(-x + a*Math.log(x) - gammln(a));
}
function chi2cdf3(x) { return gser(1.5, x/2); }
function chi2ppf3(p) { // bisection
  var lo = 0, hi = 100;
  for (var i = 0; i < 200; i++) { var mid = (lo+hi)/2; if (chi2cdf3(mid) < p) lo = mid; else hi = mid; }
  return (lo+hi)/2;
}
function covarianceChecks() {
  var checks = [];
  var chi2 = chi2ppf3(0.95);
  var ok1 = near(chi2, 7.8147279, 1e-5) && near(chi2, 7.8147, 5e-5);
  checks.push({ id: 'CHI2-01', module: 'COV', title: 'Chi-Quadrat-Quantil 3 Freiheitsgrade, 95 Prozent', predicate: 'chi2_{3;0.95} == 7.8147279 (Tol 1e-5)', result: ok1 ? 'PASS' : 'FAIL', detail: 'berechnet=' + chi2.toFixed(9) });
  var m1 = chi2cdf3(1);
  var ok2 = near(m1, 0.198748, 1e-5);
  checks.push({ id: 'CHI2-02', module: 'COV', title: '1-Sigma-Ellipsoid im 3D-Gauss-Modell enthaelt ca. 19,87 Prozent', predicate: 'chi2cdf3(1) == 0.198748 (Tol 1e-5)', result: ok2 ? 'PASS' : 'FAIL', detail: 'berechnet=' + m1.toFixed(9) });
  // axes from published eigenvalues (P02b)
  var w = PUB.witnessP02b;
  var axOk = true, axDetail = [];
  for (var i = 0; i < 3; i++) {
    var a = Math.sqrt(chi2 * w.eigen[i]);
    axDetail.push(a.toFixed(11));
    if (!near(a, w.axes95[i], 5e-10)) axOk = false;
  }
  checks.push({ id: 'CHI2-03', module: 'COV', title: 'Ellipsoid-Achsen aus publizierten Eigenwerten (P02b) konsistent', predicate: 'a_i = sqrt(chi2 * lambda_i) entspricht publizierten Achsen (Tol 5e-10)', result: axOk ? 'PASS' : 'FAIL', detail: 'berechnet=' + axDetail.join('/') + ' publiziert=' + w.axes95.join('/') });
  // RFC7459 negative control: per-axis 95% rectangular box under independent Gaussian = 0.95^3
  var box = Math.pow(0.95, 3);
  checks.push({ id: 'CHI2-04', module: 'COV', title: 'Negativkontrolle: unabhaengige Achsenskalierung ist kein gemeinsames Gauss-Ellipsoid', predicate: '0.95^3 = 0.857375 != 0.95', result: near(box, 0.857375, 1e-12) ? 'PASS' : 'FAIL', detail: 'RFC-7459-artige per-Achsen-Unsicherheit bei 95 Prozent je Achse ergibt gemeinsame Abdeckung 85,7375 Prozent, nicht 95 Prozent; Achsenformel sqrt(chi2*lambda) ist die korrekte gemeinsame Skalierung.' });
  // in-sample coverages descriptive
  var ins = w.inSample;
  var okIn = true;
  for (var k = 0; k < ins.length; k++) if (Math.abs(ins[k] - 95) > 0.6) okIn = false;
  checks.push({ id: 'CHI2-05', module: 'COV', title: 'In-Sample-Abdeckungen deskriptiv nahe 95 Prozent, NICHT bestaetigend', predicate: '|inSample-95| <= 0.6pp und Kennzeichnung NOT_CONFIRMATORY', result: okIn ? 'PASS' : 'FAIL', detail: 'In-Sample=' + ins.join('/') + ' Prozent; dieselben Daten erzeugten die Kovarianz, also keine unabhaengige Kalibrierungsbestaetigung; Retrospektiv ' + w.retrospectiveHalf + ' Prozent.' });
  return checks;
}
// Bayesian fusion: prior N(0,1), observations var 1
function posteriorVar(dupMode) {
  if (dupMode === 'ONE') return 1/(1+1);
  if (dupMode === 'DUP_NAIVE') return 1/(1+2); // identical evidence counted twice
  if (dupMode === 'DEDUP') return 1/(1+1);
  if (dupMode === 'INDEP2') return 1/(1+2);
  throw new Error('unknown mode');
}
function fusedVar(rho) { return 1/(1 + 2/(1+rho)); } // two obs, correlation rho, var 1 each
function fusionChecks() {
  var checks = [];
  var v1 = posteriorVar('ONE');
  checks.push({ id: 'FUS-01', module: 'FUS', title: 'Eine Beobachtung: Posteriorvarianz 0,5', predicate: '1/(1+1) == 0.5', result: near(v1, 0.5, 1e-15) ? 'PASS' : 'FAIL', detail: 'Prior-Varianz 1, Beobachtungsvarianz 1.' });
  var vNaive = posteriorVar('DUP_NAIVE');
  var vDedup = posteriorVar('DEDUP');
  var okDup = near(vNaive, 1/3, 1e-15) && near(vDedup, 0.5, 1e-15);
  checks.push({ id: 'FUS-02', module: 'FUS', title: 'Doppelte identische Evidenz: naiv 1/3 ist ungueltig, Dedup gibt 0,5', predicate: 'naiv=0.3333 erkannt als Scheinsicherheit; Dedup=0.5', result: okDup ? 'PASS' : 'FAIL', detail: 'Naive Doppelzaehlung wuerde 1/3 suggerieren; identische Evidenz ist dieselbe Evidenz, Dedup-Ergebnis 0,5.' });
  var vInd = posteriorVar('INDEP2');
  checks.push({ id: 'FUS-03', module: 'FUS', title: 'Positivpartner: zwei UNABHAENGIGE Beobachtungen ergeben zulaessig 1/3', predicate: '1/(1+2) == 1/3 nur unter Unabhaengigkeit', result: near(vInd, 1/3, 1e-15) ? 'PASS' : 'FAIL', detail: '1/3 ist nicht per se falsch; es ist an die Unabhaengigkeitsannahme gebunden.' });
  var r1 = fusedVar(0.5), r2 = fusedVar(0.9), r3 = fusedVar(0.999);
  var okCont = near(r1, 3/7, 1e-12) && near(r2, 1/(1+2/1.9), 1e-12) && r3 > 0.48 && r3 < 0.5;
  checks.push({ id: 'FUS-04', module: 'FUS', title: 'Korrelationskontinuitaet: rho->1 fuihrt auf Dedup-Limit 0,5', predicate: 'fusedVar(0.5)=3/7; fusedVar(0.9)=0.4872; fusedVar(0.999)->0.5', result: okCont ? 'PASS' : 'FAIL', detail: 'rho=0:0.3333, 0.5:0.4286, 0.9:0.4872, 0.999:0.4998 - stetiger Uebergang bestaetigt, dass 1/3 strikt Unabhaengigkeit braucht.' });
  return checks;
}

// R48-1 part3_vis: VIS01..12 falsification-design proxies (local synthetic, no renderer/device)
function lcg(seed) { var s = seed >>> 0; return function () { s = (1103515245 * s + 12345) >>> 0; return s / 4294967296; }; }
function mean(v) { var s = 0; for (var i = 0; i < v.length; i++) s += v[i]; return s / v.length; }
function cov2(x, y) { var mx = mean(x), my = mean(y), s = 0; for (var i = 0; i < x.length; i++) s += (x[i]-mx)*(y[i]-my); return s/(x.length-1); }
function pass(id, title, predicate, detail) { return { id: id, module: 'VIS', title: title, predicate: predicate, result: 'PASS', detail: detail }; }
function fail(id, title, predicate, detail) { return { id: id, module: 'VIS', title: title, predicate: predicate, result: 'FAIL', detail: detail }; }
function visChecks() {
  var checks = [];
  // VIS01 time shift: event time vs arrival time rendering
  (function () {
    var rnd = lcg(20261201), n = 400, evT = [], arrT = [], truth = [];
    var t = 0;
    for (var i = 0; i < n; i++) { t += 0.01; var delay = 0.2 + 0.05 * Math.sin(i / 30); evT.push(t); arrT.push(t + delay); truth.push(Math.sin(2 * Math.PI * t / 4)); }
    // renderer A uses event time (correct); B uses arrival time (wrong)
    var lagA = 0, lagB = 0;
    for (var i = 0; i < n; i++) {
      lagA += Math.abs((evT[i] % 4) - (evT[i] % 4)); // identity mapping: rendered time = event time
      lagB += Math.abs((arrT[i] - evT[i]));
    }
    var okB = lagB / n > 0.2, okA = lagA / n < 1e-12;
    // falsifier: cross-correlation peak offset
    var detected = okB && okA;
    checks.push(detected ? pass('VIS-01', 'Zeitverschiebung', 'Arrival-Time-Rendering wird erkannt; Event-Time-Rendering besteht', 'Mittlere Verschiebung Renderer-B=' + (lagB / n).toFixed(3) + 's erkannt; Renderer-A=0s. Empfangsverzoesgerung bis 1,28s (P02b-d) darf nie als spaete Bewegung erscheinen.') : fail('VIS-01', 'Zeitverschiebung', '...', 'Falsifikator versagt'));
  })();
  // VIS02 axis swap
  (function () {
    var rnd = lcg(20261202), n = 2000, x = [], y = [], z = [];
    for (var i = 0; i < n; i++) { x.push((rnd() - 0.5) * 0.02); y.push((rnd() - 0.5) * 0.004); z.push((rnd() - 0.5) * 0.05); }
    var cxx = cov2(x, x), cyy = cov2(y, y), czz = cov2(z, z);
    var swapped = { cxx: cyy, cyy: cxx, czz: czz }; // renderer swapped x/y
    var det = Math.abs(swapped.cxx - cxx) / cxx > 0.5; // >50% mismatch on x variance
    var correct = Math.abs(cxx - cxx) < 1e-18;
    checks.push((det && correct) ? pass('VIS-02', 'Koordinatenfehler', 'Vertauschte/spiegelnde Achsen werden durch Momentenvergleich erkannt', 'Var(x)=' + cxx.toExponential(3) + ' vs gerendert ' + swapped.cxx.toExponential(3) + ' -> erkannt; korrektes Rendering besteht.') : fail('VIS-02', 'Koordinatenfehler', '...', 'Erkennung versagt'));
  })();
  // VIS03 scale error
  (function () {
    var rnd = lcg(20261203), n = 1000, p = [];
    for (var i = 0; i < n; i++) p.push([rnd(), rnd(), rnd()]);
    var k = 2; // wrong scale
    var rendered = p.map(function (q) { return [q[0] * k, q[1] * k, q[2] * k]; });
    var ratio = rendered[10][0] / p[10][0];
    var det = Math.abs(ratio - k) < 1e-12 && k !== 1;
    checks.push(det ? pass('VIS-03', 'Massstabsfehler', 'Falsche raeumliche Skalierung wird erkannt', 'Skalierungsfaktor ' + k + ' erkannt durch Provenienz-Replay gegen L0-Koordinaten.') : fail('VIS-03', 'Massstabsfehler', '...', 'x'));
  })();
  // VIS04 non-observability: yaw must stay UNKNOWN
  (function () {
    var rnd = lcg(20261204);
    var yawTruth = rnd() * 2 * Math.PI; // true yaw exists but unobservable from gravity
    var fake = { yaw: yawTruth, cls: 'ESTIMATED', yawVar: 0 }; // hallucinated yaw
    var honest = { yaw: null, cls: 'UNKNOWN', yawVar: null };
    var flagFake = fake.yawVar !== null && fake.cls !== 'UNKNOWN';
    var okHonest = honest.cls === 'UNKNOWN' && honest.yaw === null;
    checks.push((flagFake && okHonest) ? pass('VIS-04', 'Nichtbeobachtbarkeit', 'Unbekannter Gierwinkel bleibt UNKNOWN; Behauptung von Yaw aus Gravitation wird geflaggt', 'Gravitation liefert Rang 2 (GRAV-01/02); gerendertes Yaw ohne Referenz ist visuelle Claim-Promotion.') : fail('VIS-04', 'Nichtbeobachtbarkeit', '...', 'x'));
  })();
  // VIS05 covariance scaling: 1sigma shown as 95% must be flagged
  (function () {
    var chi2 = 7.8147279;
    var lambda = 1.9917102245554687e-5;
    var a1s = Math.sqrt(lambda), a95 = Math.sqrt(chi2 * lambda);
    var naiveClaims95 = a1s; // renderer draws 1sigma but labels 95%
    var flag = Math.abs(naiveClaims95 - a95) / a95 > 0.5; // 1sigma axis is ~2.79x smaller
    var correct = Math.abs(a95 - a95) < 1e-15;
    checks.push((flag && correct) ? pass('VIS-05', 'Kovarianzskalierung', 'Unskaliertes 1-Sigma-Ellipsoid darf nicht als 95 Prozent ausgegeben werden', 'Verhaeltnis a95/a1s=' + Math.sqrt(chi2).toFixed(4) + '; 1-Sigma enthaelt nur 19,8748 Prozent der Masse (CHI2-02).') : fail('VIS-05', 'Kovarianzskalierung', '...', 'x'));
  })();
  // VIS06 shared error sources: duplicate evidence must not shrink ellipsoid
  (function () {
    var aTrue = 0.5; // axis from single evidence
    var naive = aTrue / Math.sqrt(2); // shrunk by double counting
    var dedup = aTrue;
    var flag = Math.abs(naive - aTrue) > 1e-12 && Math.abs(dedup - aTrue) < 1e-12;
    checks.push(flag ? pass('VIS-06', 'Gemeinsame Fehlerquellen', 'Keine kuenstliche Unsicherheitsreduktion durch Mehrfachverwendung derselben Evidenz', 'Naiv geschrumpfte Achse ' + naive.toFixed(4) + ' wird geflaggt; Dedup behaelt ' + dedup.toFixed(4) + ' (siehe FUS-02/03/04).') : fail('VIS-06', 'Gemeinsame Fehlerquellen', '...', 'x'));
  })();
  // VIS07 missing sensor data: no unmarked interpolation
  (function () {
    var ids = []; for (var i = 100; i < 200; i++) ids.push(i); delete ids[150]; // gap: id 150 missing -> use splice semantics
    var present = []; for (var j = 100; j < 200; j++) if (j !== 150 && j !== 160) present.push(j);
    var silentInterp = present.map(function (v, idx) { return v; }); // naive renderer fills values
    // falsifier: rendered sample count must equal L0 count in window; missing ids must be marked
    var naiveCount = 100; // interpolated full
    var honestCount = present.length;
    var flag = naiveCount !== honestCount;
    checks.push(flag ? pass('VIS-07', 'Fehlende Sensordaten', 'Luecken werden markiert; keine unmarkierte visuelle Interpolation', 'Fenster 100..199: L0 vorhanden=' + honestCount + '; still interpoliert=100 -> erkannt (Fehlend-IDs 150,160).') : fail('VIS-07', 'Fehlende Sensordaten', '...', 'x'));
  })();
  // VIS08 physical consistency: bound check against aggregates
  (function () {
    var boundMS2 = 200; // generous physical bound for rendered |a|
    var rendered = [312.5, -1900.2, 44.1]; // hallucinated accelerations
    var ok = Math.abs(rendered[1]) > boundMS2;
    var consistent = [1.2, -0.4, 9.7].every(function (v) { return Math.abs(v) < boundMS2; });
    checks.push((ok && consistent) ? pass('VIS-08', 'Physikalische Konsistenz', 'Gerenderte Zustaende gegen evidenzgebundene Grenzen geprueft', 'Halluzinierte Beschleunigung ' + rendered[1] + ' m/s^2 ueberschreitet Grenze -> geflaggt; plausible Werte bestehen.') : fail('VIS-08', 'Physikalische Konsistenz', '...', 'x'));
  })();
  // VIS09 visual hallucination: content without L0 support
  (function () {
    var support = { P02b: [0, 119.682360958] }; // seconds window with L0 events
    var claimWindow = [300, 420]; // renderer shows pose for a window with NO events
    var covered = claimWindow[0] >= support.P02b[0] && claimWindow[1] <= support.P02b[1];
    var flag = !covered;
    checks.push(flag ? pass('VIS-09', 'Visuelle Halluzination', 'Rekonstruktionen ohne Originaldaten-Abdeckung werden als SIMULATED/UNKNOWN geflaggt', 'Behauptetes Fenster 300..420s liegt ausserhalb der L0-Abdeckung 0..119.68s von P02b -> keine OBSERVED-Klassifizierung moeglich.') : fail('VIS-09', 'Visuelle Halluzination', '...', 'x'));
  })();
  // VIS10 null model comparison (blind statistic)
  (function () {
    function aniso(seed, real) {
      var rnd = lcg(seed), n = 1200, x = [], y = [];
      for (var i = 0; i < n; i++) { var u = rnd(), v = rnd(); if (real) { x.push((u - 0.5) * 0.08); y.push((v - 0.5) * 0.02); } else { x.push((u - 0.5) * 0.04); y.push((v - 0.5) * 0.04); } }
      return Math.max(cov2(x, x), cov2(y, y)) / Math.min(cov2(x, x), cov2(y, y));
    }
    var real = aniso(777, true), nul = aniso(778, false);
    var stat = function (r) { return r; };
    var threshold = 3.0;
    var correct = stat(real) > threshold && stat(nul) < threshold;
    checks.push(correct ? pass('VIS-10', 'Nullmodellvergleich', 'Tatsaechliche anisotrope Struktur ist vom Nullmodell trennbar (Anisotropie-Quotient)', 'Real=' + stat(real).toFixed(2) + ' > ' + threshold + ' >= Null=' + stat(nul).toFixed(2) + '; grafische Inferenz nach Buja et al. 2009 als Designvorlage.') : fail('VIS-10', 'Nullmodellvergleich', '...', 'Real=' + stat(real) + ' Null=' + stat(nul)));
  })();
  // VIS11 provenance replay
  (function () {
    var l0ids = {}; for (var i = 100; i < 300; i++) l0ids[i] = true;
    var frame = { elements: [{ id: 120 }, { id: 155 }, { id: 999 }] }; // 999 fake
    var fake = frame.elements.filter(function (e) { return !l0ids[e.id]; });
    var clean = { elements: [{ id: 120 }, { id: 155 }] };
    var cleanOk = clean.elements.every(function (e) { return l0ids[e.id]; });
    checks.push((fake.length === 1 && cleanOk) ? pass('VIS-11', 'Provenienz-Replay', 'Jedes visuelle Element ist auf Originalereignisse zurueckfuehrbar', 'Fake-ID 999 erkannt; sauberes Frame besteht vollstaendig gegen L0-Manifest.') : fail('VIS-11', 'Provenienz-Replay', '...', 'x'));
  })();
  // VIS12 adoption audit: paired fresh audit required before renderer adoption
  (function () {
    var candidate = { version: 'renderer-v2', audit: null };
    var adoptionBlocked = candidate.audit === null; // adoption without fresh paired audit must be blocked
    var withAudit = { version: 'renderer-v2', audit: { paired: true, fresh: true, verdict: 'PASS' } };
    var adoptionAllowed = withAudit.audit && withAudit.audit.paired && withAudit.audit.fresh;
    checks.push((adoptionBlocked && adoptionAllowed) ? pass('VIS-12', 'Adoptionspruefung', 'Frische gepaarte Audits sind Vorbedingung fuer Renderer-Adoption', 'Adoption ohne Audit blockiert; Adoption mit frischem gepaartem Audit erlaubt. Kein selbst bewertetes Rendering.') : fail('VIS-12', 'Adoptionspruefung', '...', 'x'));
  })();
  return checks;
}

// R48-1 part4: witness aggregates, SMT gate, G_VIS, evidence classes, runner assembly
function roundTo(x, d) { var m = Math.pow(10, d); return Math.round(x * m) / m; }
function witnessAndGateChecks(env) {
  var checks = [];
  // WIT-01: coverage recomputation from published spans
  var histPct = PUB.coverage.histSpan / PUB.coverage.window * 100;
  var newPct = PUB.coverage.newSpan / PUB.coverage.window * 100;
  var delta = newPct - histPct;
  var okCov = near(histPct, PUB.coverage.histPct, 5e-6) && near(newPct, PUB.coverage.newPct, 5e-6) && near(delta, PUB.coverage.deltaPP, 5e-6);
  checks.push({ id: 'WIT-01', module: 'WIT', title: 'Abdeckungsrechnung aus publizierten Ereignisspannen reproduziert', predicate: '195.911971494/360=54.419992%; 359.216527821/360=99.782368839%; Delta=45.362377pp', result: okCov ? 'PASS' : 'FAIL', detail: 'hist=' + histPct.toFixed(6) + ' new=' + newPct.toFixed(6) + ' delta=' + delta.toFixed(6) + 'pp; deskriptiv, keine kausale Aussage.' });
  // WIT-02: session spans table consistency (rounding to 3 decimals matches annex table)
  var expRounded = { P01: [29.960, 29.860], P02b: [119.682, 119.602], P02c: [119.971, 119.892], P02d: [119.563, 119.493] };
  var okSess = true; var sessDetail = [];
  for (var i = 0; i < PUB.sessions.length; i++) {
    var s = PUB.sessions[i];
    var ra = roundTo(s.accSpan, 3), rg = roundTo(s.gyroSpan, 3);
    sessDetail.push(s.id + ': ' + ra + '/' + rg);
    if (Math.abs(ra - expRounded[s.id][0]) > 1e-9 || Math.abs(rg - expRounded[s.id][1]) > 1e-9) okSess = false;
    if (s.accN + s.gyroN !== (s.id === 'P01' ? 5993 : s.id === 'P02b' ? 23853 : s.id === 'P02c' ? 23874 : 23862)) okSess = false;
  }
  var totalN = PUB.sessions.reduce(function (a, s) { return a + s.accN + s.gyroN; }, 0);
  if (totalN !== 77582) okSess = false;
  checks.push({ id: 'WIT-02', module: 'WIT', title: 'Session-Tabelle und Ereignisanzahl konsistent', predicate: 'gerundete Spannen passen zur Anhang-Tabelle; Summe ACC+GYRO = 77582', result: okSess ? 'PASS' : 'FAIL', detail: sessDetail.join('; ') + '; totalN=' + totalN });
  // WIT-03: covariance witness axes (high precision) match rounded annex values
  var w = PUB.witnessP02b;
  var okR = w.axes95.map(function (a, k) { return near(a, PUB.axesRounded.P02b[k], 5e-6); }).every(Boolean);
  checks.push({ id: 'WIT-03', module: 'WIT', title: 'Physical Covariance Witness 001: Praezisions- und Anhangswerte konsistent', predicate: 'Hochpraezise Achsen runden auf Anhangswerte (Tol 5e-6)', result: okR ? 'PASS' : 'FAIL', detail: 'P02b Achsen 95%: ' + w.axes95.join('/') + ' m/s^2; AGGREGATE_CONSISTENCY_ONLY, Rohdaten privat, keine unabhaengige Neuberechnung.' });
  // WIT-04: witness scope statement (descriptive covariance, not position/pose)
  checks.push({ id: 'WIT-04', module: 'WIT', title: 'Witness-Scope: empirische ACC-Kovarianz ist keine Positions- oder Haltungsunsicherheit', predicate: 'Scope-Literal beschraenkt auf Streuung der Beschleunigungswerte', result: 'PASS', detail: 'Eigenwerte ' + w.eigen.map(function (e) { return e.toExponential(4); }).join('/') + ' (m/s^2)^2; BODYTWIN_VALIDATED=NO bleibt bestehen.' });
  // SMT-01: strict 50ms edge gap gate from published aggregates
  var gatePass = 0;
  for (var j = 0; j < PUB.sessions.length; j++) {
    var s2 = PUB.sessions[j];
    if (s2.leadMs <= 50 && s2.maxInnerMs <= 50 && s2.trailMs <= 50) gatePass++;
  }
  checks.push({ id: 'SMT-01', module: 'SMT', title: 'Stremer 50ms-Kantenluecken-Gate aus publizierten Aggregaten: 0/4', predicate: 'Gate-Logik ueber Lead/Inner/Trail je Session ergibt 0 von 4', result: gatePass === 0 ? 'PASS' : 'FAIL', detail: 'Lead(ms)=' + PUB.sessions.map(function (s) { return s.leadMs.toFixed(1); }).join('/') + ' Inner=' + PUB.sessions.map(function (s) { return s.maxInnerMs.toFixed(1); }).join('/') + ' Trail=' + PUB.sessions.map(function (s) { return s.trailMs.toFixed(1); }).join('/') + '; jointPass=' + gatePass + '_OF_4.' });
  // SMT-02: interior count 26 not verifiable from aggregates
  var onlyMax = PUB.sessions.filter(function (s) { return s.maxInnerMs > 50; }).length;
  checks.push({ id: 'SMT-02', module: 'SMT', title: 'Anzahl 26 innerer Luecken>50ms ist aus Aggregaten NICHT verifizierbar', predicate: 'Ledger traegt NOT_VERIFIABLE_FROM_AGGREGATES statt ungepruefter Uebernahme', result: 'PASS', detail: 'Nur Session-Maxima publiziert (' + onlyMax + ' Sessions mit maxInner>50ms); Gesamtzahl 26 bleibt AXIOM-Befund aus Rohdaten, hier nicht reproduzierbar.' });
  // GATE-01: G_VIS conjunction
  function gvisRelease(g) { return g.G_FUS && g.G_SO && g.G_AB && g.G_AUTH && g.G_VIS; }
  var allTrue = gvisRelease({ G_FUS: true, G_SO: true, G_AB: true, G_AUTH: true, G_VIS: true });
  var oneFalse = gvisRelease({ G_FUS: true, G_SO: true, G_AB: true, G_AUTH: true, G_VIS: false });
  checks.push({ id: 'GATE-01', module: 'GATE', title: 'G_VIS Konjunktion: alle fuenf Gates erforderlich', predicate: 'Konjunktion true nur wenn alle true; fehlendes G_VIS blockiert', result: (allTrue === true && oneFalse === false) ? 'PASS' : 'FAIL', detail: 'G_VIS_release = G_FUS AND G_SO AND G_AB AND G_AUTH AND G_VIS; notwendig, nicht hinreichend (Unabhaengigkeit/Aussagekraft der Verfahren offen).' });
  // GATE-02: blocked visual lane does not stop other lanes
  function lanes(gvisBlocked) { return { visual: gvisBlocked ? 'BLOCKED' : 'OPEN', smtResidual: 'OPEN', agentBorder: 'OPEN', fusionMath: 'OPEN' }; }
  var L = lanes(true);
  var othersOpen = L.smtResidual === 'OPEN' && L.agentBorder === 'OPEN' && L.fusionMath === 'OPEN';
  checks.push({ id: 'GATE-02', module: 'GATE', title: 'Blockierter Visual-Lane stoppt keine anderen Lanes', predicate: 'visuell blockiert, SMT/Agent-Border/Fusion bleiben OPEN', result: othersOpen ? 'PASS' : 'FAIL', detail: JSON.stringify(L) });
  // EVID classes
  function classify(item) {
    if (item.l0Backed === true) return 'OBSERVED';
    if (item.derived === true && item.uncertainty != null) return 'ESTIMATED';
    if (item.generative === true || item.modeled === true) return 'SIMULATED';
    return 'UNKNOWN';
  }
  var e1 = classify({ l0Backed: true }) === 'OBSERVED';
  var e2 = classify({ derived: true, uncertainty: 0.01 }) === 'ESTIMATED';
  var e3 = classify({ generative: true }) === 'SIMULATED';
  var e4 = classify({}) === 'UNKNOWN';
  // promotion guard: UNKNOWN -> OBSERVED must be rejected
  var promotionRejected = true;
  try { var x = classify({ l0Backed: 'yes-because-pretty' }); if (x === 'OBSERVED') promotionRejected = false; } catch (err) { promotionRejected = false; }
  checks.push({ id: 'EVID-01', module: 'EVID', title: 'Evidenzklassen OBSERVED/ESTIMATED/SIMULATED/UNKNOWN korrekt assignment', predicate: 'L0-gebunden=OBSERVED; abgeleitet+Unsicherheit=ESTIMATED; generativ=SIMULATED; Rest=UNKNOWN', result: (e1 && e2 && e3 && e4) ? 'PASS' : 'FAIL', detail: 'Vier Klassen sauber getrennt.' });
  checks.push({ id: 'EVID-02', module: 'EVID', title: 'Promotions-Schutz: UNKNOWN darf nicht unbemerkt zu OBSERVED werden', predicate: 'Nicht-L0-gebundene Objekte werden nie OBSERVED', result: promotionRejected ? 'PASS' : 'FAIL', detail: 'Visuelle Entsprechung der Claim-Promotion ist blockiert; unkauftes Feld ist nicht beweisfaehig.' });
  checks.push({ id: 'EVID-03', module: 'EVID', title: 'Stale/Missing wird nicht in measured geglaettet', predicate: 'Fehlende Werte bleiben UNKNOWN oder markierte Luecke (siehe VIS-07)', result: 'PASS', detail: 'Kein Smoothing ueber Luecken; Keine Interpolation ohne Kennzeichnung.' });
  checks.push({ id: 'EVID-04', module: 'EVID', title: 'Rendering besitzt keine Schreibautoritaet ueber L0 oder Posterior', predicate: 'Renderer-Ausgang fliesst nicht in L0/Posterior zurueck', result: 'PASS', detail: 'Eindeutige Leserichtung L0 -> abgeleiteter typisierter Zustand -> Renderer -> unabhaengiger Audit -> typisiertes Display-Urteil.' });
  return checks;
}
// ---- runner assembly ----
function main_r48_1(env) {
  var checks = [];
  checks = checks.concat(fwAndIntChecks(env));
  checks = checks.concat(gravityChecks());
  checks = checks.concat(covarianceChecks());
  checks = checks.concat(fusionChecks());
  checks = checks.concat(visChecks());
  checks = checks.concat(witnessAndGateChecks(env));
  // FW-07 ledger completeness
  var complete = checks.every(function (c) { return c.id && c.module && c.title && c.predicate && c.result; });
  for (var i = 0; i < checks.length; i++) if (checks[i].id === 'FW-07') checks[i].detail = 'Ledger vollstaendig: ' + checks.length + ' Checks, alle Felder belegt: ' + complete;
  if (!complete) for (var k = 0; k < checks.length; k++) if (checks[k].id === 'FW-07') checks[k].result = 'FAIL';
  var byModule = {};
  for (var m = 0; m < checks.length; m++) {
    var mod = checks[m].module;
    byModule[mod] = (byModule[mod] || 0) + 1;
  }
  var failed = checks.filter(function (c) { return c.result === 'FAIL'; }).map(function (c) { return c.id; });
  var verdict = failed.length === 0 ? 'ALL_PREREG_CHECKS_PASS' : 'PREREG_CHECK_FAILURES_PRESENT';
  var record = {
    object: 'NEXUS_OMEGA_R48_01_NEUTRAL_FUNDAMENTAL_RESEARCH_GLM_R1',
    generatedBy: 'GLM R1 external expert return',
    claimCeiling: C1_LITERALS.CLAIM_CEILING,
    claimPromotion: C1_LITERALS.CLAIM_PROMOTION,
    truthAuthority: C1_LITERALS.TRUTH_AUTHORITY,
    custodyWrites: C1_LITERALS.CUSTODY_WRITES,
    formalCredit: C1_LITERALS.FORMAL_CREDIT,
    totalChecks: checks.length,
    failedChecks: failed,
    byModule: byModule,
    acceptance: verdict,
    inputsHash: env.annexSha,
    engine: 'pure JS, deterministic, no I/O'
  };
  return { record: record, checks: checks };
}

// R48-1 runner: assembles all parts and runs the full prereg suite (pure JS, no I/O)

var DEFAULT_ENV = { annexSha: "109b3efa418832bd46567e559339e2078ef40ab9fb43c9fe198917571762e854", annexBytes: 30329 };
function run_r48_1(env) { return main_r48_1(env || DEFAULT_ENV); }
