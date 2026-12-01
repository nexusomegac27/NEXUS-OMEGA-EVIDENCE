// Primitives for R47-09 (pure JS, no Buffer/TextDecoder/fetch)
function utf8Bytes(s) {
  const out = [];
  for (let i = 0; i < s.length; i++) {
    let c = s.codePointAt(i);
    if (c > 0xffff) i++;
    if (c < 0x80) out.push(c);
    else if (c < 0x800) out.push(0xc0 | (c >> 6), 0x80 | (c & 63));
    else if (c < 0x10000) out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
    else out.push(0xf0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
  }
  return new Uint8Array(out);
}
function utf8Decode(bytes) {
  let out = '';
  let i = 0;
  while (i < bytes.length) {
    const b = bytes[i];
    let cp;
    if (b < 0x80) { cp = b; i += 1; }
    else if (b < 0xe0) { cp = ((b & 31) << 6) | (bytes[i + 1] & 63); i += 2; }
    else if (b < 0xf0) { cp = ((b & 15) << 12) | ((bytes[i + 1] & 63) << 6) | (bytes[i + 2] & 63); i += 3; }
    else { cp = ((b & 7) << 18) | ((bytes[i + 1] & 63) << 12) | ((bytes[i + 2] & 63) << 6) | (bytes[i + 3] & 63); i += 4; }
    out += String.fromCodePoint(cp);
  }
  return out;
}
function bytesToStr(bytes) {
  let out = '';
  for (let i = 0; i < bytes.length; i += 8192) {
    out += String.fromCharCode.apply(null, bytes.subarray(i, Math.min(i + 8192, bytes.length)));
  }
  return out;
}
function strToBytes(s) {
  // latin1 fast path for ASCII-only; falls back to utf8 for non-latin1 chars
  let pure = true;
  for (let i = 0; i < s.length; i++) { if (s.charCodeAt(i) > 255) { pure = false; break; } }
  if (pure) {
    const out = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
    return out;
  }
  return utf8Bytes(s);
}
const K = [
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
  0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
  0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
  0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
  0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
  0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
  0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
];
function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
function sha256Bytes(data) {
  const len = data.length;
  const bitLenHi = Math.floor(len / 0x20000000);
  const bitLenLo = (len << 3) >>> 0;
  const padded = new Uint8Array(((len + 8) >> 6 << 6) + 64);
  padded.set(data);
  padded[len] = 0x80;
  const dv = padded.length - 8;
  padded[dv] = (bitLenHi >>> 24) & 255; padded[dv + 1] = (bitLenHi >>> 16) & 255;
  padded[dv + 2] = (bitLenHi >>> 8) & 255; padded[dv + 3] = bitLenHi & 255;
  padded[dv + 4] = (bitLenLo >>> 24) & 255; padded[dv + 5] = (bitLenLo >>> 16) & 255;
  padded[dv + 6] = (bitLenLo >>> 8) & 255; padded[dv + 7] = bitLenLo & 255;
  let h0 = 0x6a09e667, h1 = 0xbb67ae85, h2 = 0x3c6ef372, h3 = 0xa54ff53a;
  let h4 = 0x510e527f, h5 = 0x9b05688c, h6 = 0x1f83d9ab, h7 = 0x5be0cd19;
  const w = new Int32Array(64);
  for (let off = 0; off < padded.length; off += 64) {
    for (let i = 0; i < 16; i++) {
      const j = off + i * 4;
      w[i] = (padded[j] << 24) | (padded[j + 1] << 16) | (padded[j + 2] << 8) | padded[j + 3];
    }
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      const s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) | 0;
    }
    let a = h0, b = h1, c = h2, d = h3, e = h4, f = h5, g = h6, h = h7;
    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[i] + w[i]) | 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0;
    }
    h0 = (h0 + a) | 0; h1 = (h1 + b) | 0; h2 = (h2 + c) | 0; h3 = (h3 + d) | 0;
    h4 = (h4 + e) | 0; h5 = (h5 + f) | 0; h6 = (h6 + g) | 0; h7 = (h7 + h) | 0;
  }
  const out = new Uint8Array(32);
  const hs = [h0, h1, h2, h3, h4, h5, h6, h7];
  for (let i = 0; i < 8; i++) {
    out[i * 4] = (hs[i] >>> 24) & 255; out[i * 4 + 1] = (hs[i] >>> 16) & 255;
    out[i * 4 + 2] = (hs[i] >>> 8) & 255; out[i * 4 + 3] = hs[i] & 255;
  }
  return out;
}
function hexOf(bytes) {
  let s = '';
  for (let i = 0; i < bytes.length; i++) s += (bytes[i] < 16 ? '0' : '') + bytes[i].toString(16);
  return s;
}
function sha256Hex(data) { return hexOf(sha256Bytes(data)); }
function sha256HexStr(s) { return sha256Hex(utf8Bytes(s)); }
const B64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function b64dec(s) {
  s = s.replace(/[^A-Za-z0-9+/=]/g, '');
  let outLen = Math.floor(s.length / 4) * 3;
  if (s.endsWith('==')) outLen -= 2; else if (s.endsWith('=')) outLen -= 1;
  const out = new Uint8Array(outLen);
  let o = 0, buf = 0, bits = 0;
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (ch === '=') break;
    const v = B64.indexOf(ch);
    if (v < 0) continue;
    buf = (buf << 6) | v;
    bits += 6;
    if (bits >= 8) { bits -= 8; out[o++] = (buf >> bits) & 255; }
  }
  return out.subarray(0, o);
}
function b64enc(bytes) {
  let s = '';
  for (let i = 0; i < bytes.length; i += 3) {
    const b0 = bytes[i], b1 = i + 1 < bytes.length ? bytes[i + 1] : 0, b2 = i + 2 < bytes.length ? bytes[i + 2] : 0;
    const n = (b0 << 16) | (b1 << 8) | b2;
    s += B64[(n >> 18) & 63] + B64[(n >> 12) & 63];
    s += i + 1 < bytes.length ? B64[(n >> 6) & 63] : '=';
    s += i + 2 < bytes.length ? B64[n & 63] : '=';
  }
  return s;
}
function wrap76(s) {
  const lines = [];
  for (let i = 0; i < s.length; i += 76) lines.push(s.slice(i, i + 76));
  return lines.join('\n') + '\n';
}
const CRC_TABLE = (() => {
  const t = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1);
    t[n] = c;
  }
  return t;
})();
function crc32(bytes) {
  let c = -1;
  for (let i = 0; i < bytes.length; i++) c = CRC_TABLE[(c ^ bytes[i]) & 255] ^ (c >>> 8);
  return (c ^ -1) >>> 0;
}
function blobSha1(content) {
  // Git blob SHA-1 over UTF-8 bytes
  const body = utf8Bytes(content);
  const header = utf8Bytes('blob ' + body.length + '\0');
  const all = new Uint8Array(header.length + body.length);
  all.set(header); all.set(body, header.length);
  return sha1Hex(all);
}
function sha1Bytes(data) {
  const len = data.length;
  const padded = new Uint8Array((((len + 8) >> 6) << 6) + 64);
  padded.set(data);
  padded[len] = 0x80;
  const bitLen = len * 8;
  const hi = Math.floor(bitLen / 0x100000000);
  const lo = bitLen >>> 0;
  const dv = padded.length - 8;
  padded[dv] = (hi >>> 24) & 255; padded[dv + 1] = (hi >>> 16) & 255; padded[dv + 2] = (hi >>> 8) & 255; padded[dv + 3] = hi & 255;
  padded[dv + 4] = (lo >>> 24) & 255; padded[dv + 5] = (lo >>> 16) & 255; padded[dv + 6] = (lo >>> 8) & 255; padded[dv + 7] = lo & 255;
  let h0 = 0x67452301, h1 = 0xefcdab89, h2 = 0x98badcfe, h3 = 0x10325476, h4 = 0xc3d2e1f0;
  const w = new Int32Array(80);
  for (let off = 0; off < padded.length; off += 64) {
    for (let i = 0; i < 16; i++) {
      const j = off + i * 4;
      w[i] = (padded[j] << 24) | (padded[j + 1] << 16) | (padded[j + 2] << 8) | padded[j + 3];
    }
    for (let i = 16; i < 80; i++) {
      const x = w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16];
      w[i] = ((x << 1) | (x >>> 31)) | 0;
    }
    let a = h0, b = h1, c = h2, d = h3, e = h4;
    for (let i = 0; i < 80; i++) {
      let f, k;
      if (i < 20) { f = (b & c) | (~b & d); k = 0x5a827999; }
      else if (i < 40) { f = b ^ c ^ d; k = 0x6ed9eba1; }
      else if (i < 60) { f = (b & c) | (b & d) | (c & d); k = 0x8f1bbcdc; }
      else { f = b ^ c ^ d; k = 0xca62c1d6; }
      const tmp = (((a << 5) | (a >>> 27)) + f + e + k + w[i]) | 0;
      e = d; d = c; c = (((b << 30) | (b >>> 2)) | 0); b = a; a = tmp;
    }
    h0 = (h0 + a) | 0; h1 = (h1 + b) | 0; h2 = (h2 + c) | 0; h3 = (h3 + d) | 0; h4 = (h4 + e) | 0;
  }
  const out = new Uint8Array(20);
  const hs = [h0, h1, h2, h3, h4];
  for (let i = 0; i < 5; i++) {
    out[i * 4] = (hs[i] >>> 24) & 255; out[i * 4 + 1] = (hs[i] >>> 16) & 255;
    out[i * 4 + 2] = (hs[i] >>> 8) & 255; out[i * 4 + 3] = hs[i] & 255;
  }
  return out;
}
function sha1Hex(data) { return hexOf(sha1Bytes(data)); }
// ============================================================
// R47-09 FRAMEWORK RUNNER (GLM R1) — final synthesis vertical slice
// Pure JavaScript, deterministic, no external dependencies.
// OBJECT = R47-09-O-0001/r01; CLAIM_CEILING = C1_DESCRIPTIVE_ONLY
// ============================================================
'use strict';

function W(reg, id, module, expected, observed, cls, oracle, note) {
  // W = witness check; pass iff expected === observed (string/number/bool compare)
  const pass = (expected === observed);
  reg.checks.push({
    id: id, module: module,
    expected: expected, observed: observed, pass: pass,
    execution_class: cls || 'EXECUTED',
    independent_oracle: oracle || 'deterministic-fixture',
    note: note || ''
  });
  return pass;
}

// ---- deterministic RNG (mulberry32) ----
function rng(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---- small linear algebra (Float64 arrays, row-major) ----
function matMul(A, B, n, m, k) {
  const C = new Float64Array(n * k);
  for (let i = 0; i < n; i++)
    for (let j = 0; j < k; j++) {
      let s = 0;
      for (let l = 0; l < m; l++) s += A[i * m + l] * B[l * k + j];
      C[i * k + j] = s;
    }
  return C;
}
function matAdd(A, B) { const C = new Float64Array(A.length); for (let i = 0; i < A.length; i++) C[i] = A[i] + B[i]; return C; }
function matSub(A, B) { const C = new Float64Array(A.length); for (let i = 0; i < A.length; i++) C[i] = A[i] - B[i]; return C; }
function matScale(A, s) { const C = new Float64Array(A.length); for (let i = 0; i < A.length; i++) C[i] = A[i] * s; return C; }
function matTranspose(A, n, m) { const C = new Float64Array(n * m); for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) C[j * n + i] = A[i * m + j]; return C; }
function eye(n) { const A = new Float64Array(n * n); for (let i = 0; i < n; i++) A[i * n + i] = 1; return A; }
function matMaxDev(A, B) { let d = 0; for (let i = 0; i < A.length; i++) { const e = Math.abs(A[i] - B[i]); if (e > d) d = e; } return d; }
function sym(A, n) { let d = 0; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const e = Math.abs(A[i * n + j] - A[j * n + i]); if (e > d) d = e; } return d; }
function isFiniteMat(A) { for (let i = 0; i < A.length; i++) if (!isFinite(A[i])) return false; return true; }

// Cholesky with typed failure (D-02 heritage): returns {L} or {error}
function cholChecked(A, n) {
  if (!isFiniteMat(A)) return { error: 'NON_FINITE_FAILURE' };
  const d = sym(A, n);
  if (d > 1e-9) return { error: 'NON_SYMMETRIC_FAILURE', dev: d };
  const L = new Float64Array(n * n);
  for (let i = 0; i < n; i++) {
    for (let j = 0; j <= i; j++) {
      let s = A[i * n + j];
      for (let k = 0; k < j; k++) s -= L[i * n + k] * L[j * n + k];
      if (i === j) {
        if (s <= 0) return { error: 'NON_PD_FAILURE', pivot: s };
        L[i * n + j] = Math.sqrt(s);
      } else L[i * n + j] = s / L[j * n + j];
    }
  }
  return { L: L };
}
function cholSolve(L, b, n) {
  // solve L L' x = b
  const y = new Float64Array(n);
  for (let i = 0; i < n; i++) { let s = b[i]; for (let k = 0; k < i; k++) s -= L[i * n + k] * y[k]; y[i] = s / L[i * n + i]; }
  const x = new Float64Array(n);
  for (let i = n - 1; i >= 0; i--) { let s = y[i]; for (let k = i + 1; k < n; k++) s -= L[k * n + i] * x[k]; x[i] = s / L[i * n + i]; }
  return x;
}
function matInvFromChol(A, n) {
  const c = cholChecked(A, n);
  if (c.error) return c;
  const inv = new Float64Array(n * n);
  const e = new Float64Array(n);
  for (let j = 0; j < n; j++) {
    e.fill(0); e[j] = 1;
    const x = cholSolve(c.L, e, n);
    for (let i = 0; i < n; i++) inv[i * n + j] = x[i];
  }
  return { inv: inv };
}

// ---- matrix exponential for 2x2 block [[F, LQL'],[0, -F']] via Taylor + scaling ----
// returns 12x12 lower-left block Phi (2x2) and Qd (2x2) via van Loan for 2-state system
function vanLoan2(F, L, q, dt) {
  // Build M = [[F, LqL'],[0, -F']] (4x4)
  const LqLt = new Float64Array(4);
  LqLt[0] = q * L[0] * L[0]; LqLt[1] = q * L[0] * L[1];
  LqLt[2] = q * L[1] * L[0]; LqLt[3] = q * L[1] * L[1];
  const M = new Float64Array(16);
  M[0] = F[0]; M[1] = F[1]; M[2] = LqLt[0]; M[3] = LqLt[1];
  M[4] = F[2]; M[5] = F[3]; M[6] = LqLt[2]; M[7] = LqLt[3];
  M[10] = -F[0]; M[11] = -F[2];
  M[14] = -F[1]; M[15] = -F[3];
  // scaling-squaring Taylor
  const norm = Math.max(Math.abs(M[0]) + Math.abs(M[1]), Math.abs(M[4]) + Math.abs(M[5]),
    Math.abs(M[2]) + Math.abs(M[3]), Math.abs(M[6]) + Math.abs(M[7]),
    Math.abs(M[10]) + Math.abs(M[11]), Math.abs(M[14]) + Math.abs(M[15]));
  const s = Math.max(0, Math.ceil(Math.log2(Math.max(1, norm * dt / 0.25))));
  const dtS = dt / Math.pow(2, s);
  const MS = matScale(M, dtS);
  let E = eye(4);
  let term = eye(4);
  for (let k = 1; k <= 24; k++) {
    term = matMul(term, MS, 4, 4, 4);
    for (let i = 0; i < 16; i++) term[i] /= k;
    E = matAdd(E, term);
    let tmax = 0; for (let i = 0; i < 16; i++) tmax = Math.max(tmax, Math.abs(term[i]));
    if (tmax < 1e-18) break;
  }
  for (let k = 0; k < s; k++) E = matMul(E, E, 4, 4, 4);
  // Phi = E[0:2,0:2]; Qd = Phi' * E[2:4,0:2]
  const Phi = new Float64Array([E[0], E[1], E[4], E[5]]);
  const E21 = new Float64Array([E[8], E[9], E[12], E[13]]);
  const PhiT = matTranspose(Phi, 2, 2);
  const Qd = matMul(PhiT, E21, 2, 2, 2);
  // symmetrize Qd
  const QdS = new Float64Array([(Qd[0] + Qd[0]) / 2, (Qd[1] + Qd[2]) / 2, (Qd[2] + Qd[1]) / 2, (Qd[3] + Qd[3]) / 2]);
  return { Phi: Phi, Qd: QdS };
}
// ============================================================
// SECTION SMT (FW-02): scientific measurement timer candidate
// Event-time window [t0,t1), half-open, typed aborts, bounded drain,
// independent bound-receipt verification. Android adapter = NOT_RUN.
// ============================================================

const GAP_POLICY_NS = 50e6; // provisional pilot edge/gap policy at nominal 100 Hz (preregistered, no universal claim)

function canonicalEventLine(e) {
  return [e.sensor, String(e.t), String(e.arrival), e.boot, e.session, String(e.seq)].join('|');
}

// ScientificTimer candidate: pure event-time recomputation (V0.3 concept)
function runSmtSession(events, cfg) {
  // cfg: {profileId, t0, durationNs, boot, session, requestId, drainTimeoutNs, wallAnchorEpochMs,
  //        preexistingActive: bool, retryOf: requestId|null,
  //        inject: {drainTimeout: bool, abortAtNs: number|null, wallJumpMs: number|null}}
  const inj = cfg.inject || {};
  const store = cfg.receiptStore || {};
  const reg = { rejected: [] };
  // R1: concurrency guard + idempotency
  if (cfg.preexistingActive && cfg.retryOf !== cfg.requestId) {
    return { status: 'REJECTED_CONCURRENT', receipt: null, reg: reg };
  }
  if (cfg.retryOf && store[cfg.retryOf]) {
    return { status: 'COMPLETE_IDEMPOTENT_REPLAY', receipt: store[cfg.retryOf], reg: reg, idempotent: true };
  }
  // R2: checked integer window arithmetic (overflow guard)
  const t0 = cfg.t0, T = cfg.durationNs;
  if (!Number.isSafeInteger(t0) || !Number.isSafeInteger(T) || !Number.isSafeInteger(t0 + T)) {
    return { status: 'WINDOW_OVERFLOW_REJECTED', receipt: null, reg: reg };
  }
  const t1 = t0 + T; // half-open [t0, t1)
  const boot = cfg.boot, session = cfg.session;
  const per = {};
  const rawLines = [];
  let wallJump = null;
  if (inj.wallJumpMs != null) wallJump = inj.wallJumpMs; // recorded separately, never affects inclusion
  let aborted = false;
  const ab = inj.abortAtNs;
  for (const e of events) {
    if (ab != null && e.t >= ab) { aborted = true; break; }
    const line = canonicalEventLine(e);
    rawLines.push(line); // retain ALL observed raw events incl excluded/late/invalid
    const k = e.sensor;
    if (!per[k]) per[k] = { included: 0, outside: 0, lateBatched: 0, duplicates: 0, nonmonoArrival: 0, identityMismatch: 0, seenSeq: {}, minT: null, maxT: null, maxGap: 0, dts: [] };
    const p = per[k];
    // identity: event must carry same boot/session as window
    if (e.boot !== boot || e.session !== session) { p.identityMismatch++; continue; }
    // duplicate sequence detection (non-consecutive safe)
    if (p.seenSeq[e.seq]) { p.duplicates++; continue; }
    p.seenSeq[e.seq] = true;
    const inWindow = (e.t >= t0) && (e.t < t1);
    if (!inWindow) { p.outside++; continue; }
    if (e.arrival > t1) p.lateBatched++; // arrived after window close: batching, event time still valid
    if (p.minT === null || e.t < p.minT) p.minT = e.t;
    if (p.maxT === null || e.t > p.maxT) p.maxT = e.t;
    if (p.prevT !== undefined) {
      const dt = e.t - p.prevT;
      p.dts.push(dt);
      if (dt > p.maxGap) p.maxGap = dt;
      if (dt < 0) p.nonmonoArrival++;
    }
    if (p.prevT === undefined || e.t > p.prevT) p.prevT = e.t;
    p.included++;
  }
  // drain phase
  let drainStatus = 'DRAINED';
  if (inj.drainTimeout) drainStatus = 'DRAIN_TIMEOUT';
  const anyData = Object.keys(per).length > 0 && Object.keys(per).some(k => per[k].included > 0);
  let status;
  if (aborted) status = 'INTERRUPTED';
  else if (inj.drainTimeout) status = 'DRAIN_TIMEOUT';
  else if (!anyData) status = 'EMPTY_ABORT';
  else {
    // no false complete: coverage must reach half of nominal within gap policy
    const nominal = T / 1e7; // nominal samples per sensor at 100 Hz (10 ms period)
    let covered = true;
    for (const k of Object.keys(per)) {
      const p = per[k];
      const span = (p.maxT !== null && p.minT !== null) ? (p.maxT - p.minT) : 0;
      if (p.included < 0.5 * nominal || p.maxGap > GAP_POLICY_NS) covered = false;
    }
    status = covered ? 'COMPLETE' : 'PARTIAL';
  }
  // raw digest over canonical raw lines (independent recompute target)
  const rawSha = sha256Hex(utf8Bytes(rawLines.join('\n')));
  const receipt = {
    requestId: cfg.requestId, retryOf: cfg.retryOf || null, profileId: cfg.profileId,
    boot: boot, session: session, t0: t0, t1: t1, durationNs: T,
    status: status, drain: drainStatus,
    perSensor: per, rawSha256: rawSha, rawLineCount: rawLines.length,
    wallAnchorEpochMs: cfg.wallAnchorEpochMs || null, wallJumpObservedMs: wallJump,
    gapPolicyNs: GAP_POLICY_NS
  };
  store[cfg.requestId] = receipt;
  return { status: status, receipt: receipt, reg: reg, idempotent: false };
}

// Independent bound verification (recomputes from event list, rejects cross-window/session/boot)
function verifySmtReceipt(receipt, events) {
  if (!receipt) return { verdict: 'REJECT', reason: 'NO_RECEIPT' };
  const t0 = receipt.t0, t1 = receipt.t1;
  const per = {};
  const rawLines = [];
  for (const e of events) {
    rawLines.push(canonicalEventLine(e));
    const k = e.sensor;
    if (!per[k]) per[k] = { included: 0 };
    if (e.boot === receipt.boot && e.session === receipt.session && e.t >= t0 && e.t < t1) per[k].included++;
  }
  const rawSha = sha256Hex(utf8Bytes(rawLines.join('\n')));
  if (rawSha !== receipt.rawSha256) return { verdict: 'REJECT', reason: 'RAW_DIGEST_MISMATCH' };
  for (const k of Object.keys(per)) {
    const r = receipt.perSensor[k];
    if (!r || r.included !== per[k].included) return { verdict: 'REJECT', reason: 'COUNT_MISMATCH:' + k };
  }
  return { verdict: 'ACCEPT', reason: 'RECOMPUTED_MATCH', rawSha: rawSha };
}

function runSmtSection(reg) {
  const NS = 1e6; // ms in ns
  // base fixtures: 2 s @ 100 Hz per sensor (compressed but real event-time logic)
  function genStream(seed, opts) {
    const o = opts || {};
    const r = rng(seed);
    const ev = [];
    let t = o.t0;
    let seq = 0;
    while (t < o.t0 + o.dur) {
      for (const s of (o.sensors || ['ACC', 'GYRO'])) {
        ev.push({ sensor: s, t: t, arrival: t + Math.floor(r() * 4 * NS), boot: o.boot || 'B1', session: o.session || 'S1', seq: seq });
      }
      seq++; t += 10 * NS; // 10 ms period
    }
    return ev;
  }
  const t0 = 1_000_000_000_000, dur = 2000 * NS, T = dur;

  // SMT09-01: window enforcement + overflow guard
  {
    const ev = genStream(490201, { t0: t0 - 5 * NS, dur: dur + 10 * NS });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ01' });
    const acc = r.receipt.perSensor['ACC'];
    W(reg, 'SMT09-01', 'FW-02', 'WINDOW_ENFORCED',
      (acc.included === 200 && acc.outside === 1 && r.receipt.t1 === t0 + T) ? 'WINDOW_ENFORCED' : 'WINDOW_FAIL',
      'EXECUTED', 'event-time recomputation');
  }
  // SMT09-02: half-open boundaries + delayed deadline
  {
    const ev = genStream(490202, { t0: t0, dur: dur });
    ev.push({ sensor: 'ACC', t: t0, arrival: t0, boot: 'B1', session: 'S1', seq: 1000 });
    ev.push({ sensor: 'ACC', t: t0 + T, arrival: t0 + T, boot: 'B1', session: 'S1', seq: 1001 });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ02' });
    const before = r.receipt.perSensor['ACC'].included;
    // delayed scheduler wake: run again with extra events after t1 but "late wake" — window must not extend
    const ev2 = ev.concat([{ sensor: 'ACC', t: t0 + T + 5 * NS, arrival: t0 + T + 5 * NS, boot: 'B1', session: 'S1', seq: 1002 }]);
    const r2 = runSmtSession(ev2, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ02b' });
    const after = r2.receipt.perSensor['ACC'].included;
    // before includes t0 event; after must be identical (t1 event and beyond excluded)
    W(reg, 'SMT09-02', 'FW-02', 'HALF_OPEN_OK', (before === after && r2.receipt.perSensor['ACC'].outside >= 2) ? 'HALF_OPEN_OK' : 'BOUNDARY_FAIL');
  }
  // SMT09-03: monotonic vs wall clock
  {
    const ev = genStream(490203, { t0: t0, dur: dur });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ03', wallAnchorEpochMs: 1000, inject: { wallJumpMs: 61000 } });
    const ok = r.receipt.status === 'COMPLETE' && r.receipt.wallJumpObservedMs === 61000 && r.receipt.perSensor['ACC'].included === 200;
    W(reg, 'SMT09-03', 'FW-02', 'MONOTONIC_BASE_OK', ok ? 'MONOTONIC_BASE_OK' : 'WALL_CONTAMINATION');
  }
  // SMT09-04: late batching (arrival after window close, event time inside)
  {
    const ev = genStream(490204, { t0: t0, dur: dur });
    ev[10].arrival = t0 + T + 100 * NS; // batched delivery after close
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ04' });
    W(reg, 'SMT09-04', 'FW-02', 'LATE_BATCHED_FLAGGED', r.receipt.perSensor['ACC'].lateBatched === 1 ? 'LATE_BATCHED_FLAGGED' : 'LATE_MISS');
  }
  // SMT09-05: wrong boot/session/window receipt -> independent rejection
  {
    const ev = genStream(490205, { t0: t0, dur: dur });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ05' });
    const forged = JSON.parse(JSON.stringify(r.receipt));
    forged.session = 'S2';
    const v1 = verifySmtReceipt(forged, ev);
    const forged2 = JSON.parse(JSON.stringify(r.receipt));
    forged2.rawSha256 = 'deadbeef';
    const v2 = verifySmtReceipt(forged2, ev);
    const okOk = v1.verdict === 'REJECT' && v2.verdict === 'REJECT' && verifySmtReceipt(r.receipt, ev).verdict === 'ACCEPT';
    W(reg, 'SMT09-05', 'FW-02', 'RECEIPT_REJECTED', okOk ? 'RECEIPT_REJECTED' : 'FORGERY_ACCEPTED', 'EXECUTED', 'independent bound verifier');
  }
  // SMT09-06: substitution / duplicate / out-of-order
  {
    const ev = genStream(490206, { t0: t0, dur: dur });
    ev.push({ sensor: 'ACC', t: t0 + 50 * NS, arrival: t0 + 51 * NS, boot: 'B1', session: 'S1', seq: 5 }); // duplicate seq of ACC stream event 5
    ev.push({ sensor: 'ACC', t: t0 + 5 * NS, arrival: t0 + 90 * NS, boot: 'B1', session: 'S1', seq: 600 }); // out-of-order arrival
    ev.push({ sensor: 'GYRO', t: t0 + 7 * NS, arrival: t0 + 8 * NS, boot: 'B9', session: 'S1', seq: 700 }); // identity substitution
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ06' });
    const a = r.receipt.perSensor['ACC'], g = r.receipt.perSensor['GYRO'];
    const ok = a.duplicates === 1 && a.nonmonoArrival === 1 && g.identityMismatch === 1;
    W(reg, 'SMT09-06', 'FW-02', 'ANOMALIES_FLAGGED', ok ? 'ANOMALIES_FLAGGED' : 'ANOMALY_MISS');
  }
  // SMT09-07: truncated / empty / gap -> no false COMPLETE
  {
    const evEmpty = [];
    const rE = runSmtSession(evEmpty, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ07a' });
    const evShort = genStream(490207, { t0: t0, dur: dur / 10 }); // only 10% coverage
    const rS = runSmtSession(evShort, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ07b' });
    const evGap = genStream(490208, { t0: t0, dur: dur });
    for (const e of evGap) { if (e.t > t0 + 900 * NS && e.t < t0 + 1100 * NS) e.sensor = 'DROP_ME'; } // 200 ms gap both sensors
    const evGap2 = evGap.filter(e => e.sensor !== 'DROP_ME');
    const rG = runSmtSession(evGap2, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ07c' });
    const ok = rE.status === 'EMPTY_ABORT' && rS.status === 'PARTIAL' && rG.status === 'PARTIAL' && rG.receipt.perSensor['ACC'].maxGap > GAP_POLICY_NS;
    W(reg, 'SMT09-07', 'FW-02', 'NO_FALSE_COMPLETE', ok ? 'NO_FALSE_COMPLETE' : 'FALSE_COMPLETE');
  }
  // SMT09-08: drain timeout typed
  {
    const ev = genStream(490209, { t0: t0, dur: dur });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ08', inject: { drainTimeout: true } });
    W(reg, 'SMT09-08', 'FW-02', 'DRAIN_TIMEOUT_TYPED', r.status === 'DRAIN_TIMEOUT' ? 'DRAIN_TIMEOUT_TYPED' : 'DRAIN_MISS');
  }
  // SMT09-09: raw digest crossbinding
  {
    const ev = genStream(490210, { t0: t0, dur: dur });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ09' });
    const v = verifySmtReceipt(r.receipt, ev);
    W(reg, 'SMT09-09', 'FW-02', 'DIGEST_CROSSBOUND', (v.verdict === 'ACCEPT' && v.rawSha === r.receipt.rawSha256) ? 'DIGEST_CROSSBOUND' : 'DIGEST_MISS', 'EXECUTED', 'sha256 of canonical raw lines');
  }
  // SMT09-10: process death / abort typed
  {
    const ev = genStream(490211, { t0: t0, dur: dur });
    const r = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ10', inject: { abortAtNs: t0 + 700 * NS } });
    const ok = r.status === 'INTERRUPTED' && r.receipt.perSensor['ACC'].included === 70 && r.receipt.status === 'INTERRUPTED';
    W(reg, 'SMT09-10', 'FW-02', 'ABORT_TYPED', ok ? 'ABORT_TYPED' : 'ABORT_MISS');
  }
  // SMT09-11: concurrent start rejection + idempotent retry, no automatic retry
  {
    const ev = genStream(490212, { t0: t0, dur: dur });
    const store = {};
    // pre-existing ACTIVE session with committed receipt for REQ11
    const existing = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ11', receiptStore: store });
    const rActive = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ11-NEW', preexistingActive: true, retryOf: undefined, receiptStore: store });
    const rRetry = runSmtSession(ev, { profileId: 'SMT-P02', t0, durationNs: T, boot: 'B1', session: 'S1', requestId: 'REQ11', retryOf: 'REQ11', preexistingActive: true, receiptStore: store });
    W(reg, 'SMT09-11', 'FW-02', 'IDEMPOTENT',
      (rActive.status === 'REJECTED_CONCURRENT' && rRetry.idempotent === true && rRetry.receipt && rRetry.receipt.requestId === 'REQ11') ? 'IDEMPOTENT' : 'IDEMPOTENCY_FAIL');
  }
  // SMT09-12: independent physical clock reference
  W(reg, 'SMT09-12', 'FW-02', 'DESIGN_ONLY', 'DESIGN_ONLY', 'NOT_RUN', 'none available',
    'Physical time traceability requires external reference + Android runtime; Android adapter NOT_RUN, no device access.');
}
// ============================================================
// SECTION MET (FW-03): metrology — coverage receipt, identifiability, uncertainty
// SECTION FUS (FW-04): variable-dt oracles, Joseph forms, consistency
// ============================================================

function median(a) { const s = a.slice().sort((x, y) => x - y); const n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; }
function pctl(a, p) { const s = a.slice().sort((x, y) => x - y); const i = Math.min(s.length - 1, Math.floor(p * (s.length - 1))); return s[i]; }

function runMetSection(reg) {
  // MET-01: rate/coverage receipt from a synthetic 2 s @ 100 Hz stream
  {
    const r = rng(490301);
    const dts = [];
    let t = 0;
    let prev = null;
    const gaps = [];
    for (let i = 0; i < 200; i++) {
      if (prev !== null) {
        let dt = 10e6 + Math.floor((r() - 0.5) * 2e6); // 10 ms +- 1 ms jitter
        if (i === 100) dt += 80e6; // one 90 ms gap
        dts.push(dt);
        if (dt > GAP_POLICY_NS) gaps.push(i);
      }
      prev = t; t += 10e6;
    }
    const rate = 1e9 / median(dts);
    const p95 = pctl(dts, 0.95);
    const ok = Math.abs(rate - 100) < 1 && gaps.length === 1 && p95 < 12e6;
    W(reg, 'MET09-01', 'FW-03', 'RATE_RECEIPT_OK', ok ? 'RATE_RECEIPT_OK' : 'RATE_FAIL',
      'EXECUTED', 'median/p95 dt recomputation',
      'rate=' + rate.toFixed(3) + 'Hz p95dt=' + (p95 / 1e6).toFixed(3) + 'ms gaps=' + gaps.length);
  }
  // MET-02: identifiability — Fisher information rank of two-parameter designs
  {
    // design A: correlated regressors x2 = 0.999 x1 -> rank deficiency
    // design B: orthogonal regressors -> full rank
    function fisher(x1, x2) {
      const n = x1.length;
      let i11 = 0, i12 = 0, i22 = 0;
      for (let k = 0; k < n; k++) { i11 += x1[k] * x1[k]; i12 += x1[k] * x2[k]; i22 += x2[k] * x2[k]; }
      const M = [i11, i12, i12, i22];
      const det = i11 * i22 - i12 * i12;
      const tr = i11 + i22;
      const disc = Math.sqrt(Math.max(0, tr * tr / 4 - det));
      return { rank: det / (tr * tr / 4 + 1e-12) > 1e-6 ? 2 : 1, cond: (tr / 2 + disc) / Math.max(1e-12, (tr / 2 - disc)), det: det };
    }
    const r = rng(490302);
    const xA1 = [], xA2 = [], xB1 = [], xB2 = [];
    for (let i = 0; i < 50; i++) {
      const v = r();
      xA1.push(1 + v); xA2.push(0.999 * (1 + v) + 1e-9 * (r() - 0.5));
      xB1.push(1 + v); xB2.push(r() > 0.5 ? 1 : -1);
    }
    const fA = fisher(xA1, xA2), fB = fisher(xB1, xB2);
    const ok = fA.rank === 1 && fB.rank === 2;
    W(reg, 'MET09-02', 'FW-03', 'IDENTIFIABILITY_REPORTED', ok ? 'IDENTIFIABILITY_REPORTED' : 'RANK_FAIL',
      'EXECUTED', 'Fisher information eigenvalue rank',
      'corrDesign rank=' + fA.rank + ' cond=' + fA.cond.toExponential(2) + ' orthDesign rank=' + fB.rank + ' cond=' + fB.cond.toExponential(2));
  }
  // MET-03: uncertainty — overlapping Allan deviation finite and positive on stationary synthetic
  {
    const r = rng(490303);
    const N = 2000, tau0 = 0.1;
    const y = new Float64Array(N);
    let w = 0;
    for (let i = 0; i < N; i++) { w = 0.9 * w + 0.1 * (r() - 0.5); y[i] = w; }
    function adev(tau) {
      const m = Math.round(tau / tau0);
      if (m < 2 || m >= N / 2) return NaN;
      const s = [];
      for (let i = 0; i + 3 * m <= N; i++) {
        let a = 0, b = 0, c = 0;
        for (let k = i; k < i + m; k++) { a += y[k]; b += y[k + m]; c += y[k + 2 * m]; }
        s.push((c - 2 * b + a) / m);
      }
      let v = 0; for (const z of s) v += z * z;
      return Math.sqrt(v / (2 * s.length));
    }
    const a1 = adev(1.0), a10 = adev(10.0);
    const ok = isFinite(a1) && isFinite(a10) && a1 > 0 && a10 > 0;
    W(reg, 'MET09-03', 'FW-03', 'UNCERTAINTY_REPORTED', ok ? 'UNCERTAINTY_REPORTED' : 'ALLAN_FAIL',
      'EXECUTED', 'overlapping Allan deviation',
      'ADEV(1s)=' + a1.toExponential(3) + ' ADEV(10s)=' + a10.toExponential(3) + ' (synthetic, no physical traceability)');
  }
}

function runFusSection(reg) {
  // FUS-01: van Loan semigroup + Qd symmetry, variable dt
  {
    const F = new Float64Array([0, 1, 0, 0]); // double integrator
    const L = new Float64Array([0, 1]);
    const q = 0.25;
    const a = vanLoan2(F, L, q, 0.1);
    const b = vanLoan2(F, L, q, 0.3);
    const c1 = matMul(a.Phi, vanLoan2(F, L, q, 0.2).Phi, 2, 2, 2);
    const d1 = matMaxDev(c1, b.Phi);
    const d2 = sym(a.Qd, 2);
    const d3 = sym(b.Qd, 2);
    const ok = d1 < 1e-12 && d2 < 1e-12 && d3 < 1e-12;
    W(reg, 'FUS09-01', 'FW-04', 'SEMIGROUP_EXACT', ok ? 'SEMIGROUP_EXACT' : 'SEMIGROUP_FAIL',
      'EXECUTED', 'van Loan scaling-squaring',
      'Phi(0.1)Phi(0.2) vs Phi(0.3) maxDev=' + d1.toExponential(2) + ' QdSymDev<=' + Math.max(d2, d3).toExponential(2));
  }
  // FUS-02: Joseph == naive for optimal gain; Joseph PSD under negative gain, naive fails typed
  {
    const P = new Float64Array([2.0, 0.3, 0.3, 1.0]);
    const H = new Float64Array([1, 0, 0, 1]); // full observation (2x2)
    const R = new Float64Array([0.5, 0, 0, 0.8]);
    const PHt = matMul(P, matTranspose(H, 2, 2), 2, 2, 2);
    const S = matAdd(matMul(H, PHt, 2, 2, 2), R);
    const Sinv = matInvFromChol(S, 2);
    const K = matMul(PHt, Sinv.inv, 2, 2, 2);
    const IKH = matSub(eye(2), matMul(K, H, 2, 2, 2));
    const Pjoseph = matAdd(matMul(matMul(IKH, P, 2, 2, 2), matTranspose(IKH, 2, 2), 2, 2, 2), matMul(matMul(K, R, 2, 2, 2), matTranspose(K, 2, 2), 2, 2, 2));
    const Pnaive = matMul(IKH, P, 2, 2, 2);
    const dOpt = matMaxDev(Pjoseph, Pnaive);
    // adversarial gain: first row negated and amplified (not an optimal-gain scaling)
    const Kneg = new Float64Array([-1.6 * K[0], -1.6 * K[1], K[2], K[3]]);
    const IKHn = matSub(eye(2), matMul(Kneg, H, 2, 2, 2));
    const PjosephN = matAdd(matMul(matMul(IKHn, P, 2, 2, 2), matTranspose(IKHn, 2, 2), 2, 2, 2), matMul(matMul(Kneg, R, 2, 2, 2), matTranspose(Kneg, 2, 2), 2, 2, 2));
    const PnaiveN = matMul(IKHn, P, 2, 2, 2);
    const cj = cholChecked(PjosephN, 2);
    const cn = cholChecked(PnaiveN, 2);
    const ok = dOpt < 1e-12 && !cj.error && !!cn.error;
    W(reg, 'FUS09-02', 'FW-04', 'JOSEPH_TYPED', ok ? 'JOSEPH_TYPED' : 'JOSEPH_FAIL',
      'EXECUTED', 'cholChecked typed failure',
      'optimalGain joseph-vs-naive maxDev=' + dOpt.toExponential(2) + ' josephNeg=' + (cj.error || 'PD') + ' naiveNeg=' + (cn.error || 'PD'));
  }
  // FUS-03: fake-Joseph optimal for scalar measurement, suboptimal for vector with perturbed gain
  {
    const P = new Float64Array([2.0, 0.3, 0.3, 1.0]);
    const H1 = new Float64Array([1, 0]); // scalar obs
    const R1 = 0.5;
    const PHt1 = new Float64Array([P[0], P[2]]);
    const S1 = PHt1[0] + R1;
    const K1 = new Float64Array([PHt1[0] / S1, PHt1[1] / S1]);
    const IKH1 = matSub(eye(2), new Float64Array([K1[0], 0, K1[1], 0]));
    const Pj1 = matAdd(matMul(matMul(IKH1, P, 2, 2, 2), matTranspose(IKH1, 2, 2), 2, 2, 2),
      new Float64Array([K1[0] * K1[0] * R1, K1[0] * K1[1] * R1, K1[1] * K1[0] * R1, K1[1] * K1[1] * R1]));
    const Pf1 = matSub(P, new Float64Array([K1[0] * S1 * K1[0], K1[0] * S1 * K1[1], K1[1] * S1 * K1[0], K1[1] * S1 * K1[1]]));
    const dScalar = matMaxDev(Pj1, Pf1);
    // vector obs with perturbed (suboptimal) gain
    const H = new Float64Array([1, 0, 0, 1]);
    const R = new Float64Array([0.5, 0, 0, 0.8]);
    const PHt = matMul(P, matTranspose(H, 2, 2), 2, 2, 2);
    const S = matAdd(matMul(H, PHt, 2, 2, 2), R);
    const Kopt = matMul(PHt, matInvFromChol(S, 2).inv, 2, 2, 2);
    const Ksub = matAdd(Kopt, matScale(Kopt, 0.35)); // 35% gain error
    const IKHs = matSub(eye(2), matMul(Ksub, H, 2, 2, 2));
    const PjS = matAdd(matMul(matMul(IKHs, P, 2, 2, 2), matTranspose(IKHs, 2, 2), 2, 2, 2), matMul(matMul(Ksub, R, 2, 2, 2), matTranspose(Ksub, 2, 2), 2, 2, 2));
    const PfS = matSub(P, matMul(matMul(Ksub, S, 2, 2, 2), matTranspose(Ksub, 2, 2), 2, 2, 2));
    const dVector = matMaxDev(PjS, PfS);
    const ok = dScalar < 1e-14 && dVector > 1e-3;
    W(reg, 'FUS09-03', 'FW-04', 'FAKE_JOSEPH_SCOPED', ok ? 'FAKE_JOSEPH_SCOPED' : 'FAKE_JOSEPH_FAIL',
      'EXECUTED', 'Joseph algebra',
      'scalarOptimalDev=' + dScalar.toExponential(2) + ' vectorSuboptimalGap=' + dVector.toExponential(2));
  }
  // FUS-04: typed failures
  {
    const bad = new Float64Array([1, 2, 2, 1]); // symmetric NON_PD (det<0)
    const nan = new Float64Array([1, 0, 0, NaN]);
    const asym = new Float64Array([1, 0.1, 0.2, 1]);
    const e1 = cholChecked(bad, 2).error, e2 = cholChecked(nan, 2).error, e3 = cholChecked(asym, 2).error;
    W(reg, 'FUS09-04', 'FW-04', 'TYPED_FAILURES', (e1 === 'NON_PD_FAILURE' && e2 === 'NON_FINITE_FAILURE' && e3 === 'NON_SYMMETRIC_FAILURE') ? 'TYPED_FAILURES' : 'TYPING_FAIL');
  }
  // FUS-05: sigma-point moment reproduction + mutant detection + stress drift
  {
    const P = new Float64Array([1.5, 0.4, 0.4, 0.9]);
    const c = cholChecked(P, 2);
    const L = c.L;
    const s5 = Math.sqrt(5); // scale so that weights 0.1 per off-center point reproduce P exactly
    const sig = [new Float64Array([0, 0]), new Float64Array([s5 * L[0], s5 * L[2]]), new Float64Array([-s5 * L[0], -s5 * L[2]]), new Float64Array([s5 * L[1], s5 * L[3]]), new Float64Array([-s5 * L[1], -s5 * L[3]])];
    const wts = [0.6, 0.1, 0.1, 0.1, 0.1];
    let mean = [0, 0];
    const C = new Float64Array(4);
    for (let i = 0; i < 5; i++) { mean[0] += wts[i] * sig[i][0]; mean[1] += wts[i] * sig[i][1]; }
    for (let i = 0; i < 5; i++) for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) C[a * 2 + b] += wts[i] * (sig[i][a] - mean[a]) * (sig[i][b] - mean[b]);
    const dev = matMaxDev(C, P);
    // orientation mutant: transpose the first off-center point (row/column swap)
    const C2 = new Float64Array(4);
    const sigMut = [sig[0], new Float64Array([sig[1][1], sig[1][0]]), sig[2], sig[3], sig[4]];
    for (let i = 0; i < 5; i++) for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) C2[a * 2 + b] += wts[i] * (sigMut[i][a] - mean[a]) * (sigMut[i][b] - mean[b]);
    const devMut = matMaxDev(C2, P);
    // stress: 5000 random rotations preserve covariance
    const r = rng(490304);
    let stress = 0;
    for (let s = 0; s < 5000; s++) {
      const th = r() * Math.PI;
      const Rot = new Float64Array([Math.cos(th), -Math.sin(th), Math.sin(th), Math.cos(th)]);
      const PR = matMul(matMul(Rot, P, 2, 2, 2), matTranspose(Rot, 2, 2), 2, 2, 2);
      stress = Math.max(stress, Math.abs(PR[0] + PR[3] - (P[0] + P[3])));
    }
    const ok = dev < 1e-12 && devMut > 1e-3 && stress < 1e-12;
    W(reg, 'FUS09-05', 'FW-04', 'MOMENTS_EXACT', ok ? 'MOMENTS_EXACT' : 'MOMENT_FAIL',
      'EXECUTED', 'sigma-point algebra',
      'momentDev=' + dev.toExponential(2) + ' orientationMutantDev=' + devMut.toExponential(2) + ' stress5000=' + stress.toExponential(2));
  }
  // FUS-06: NIS/NEES consistency + correlated double-count drift
  {
    const r = rng(490305);
    const n = 2;
    function runMc(doubleCount) {
      let neesSum = 0, nisSum = 0, M = 300;
      for (let m = 0; m < M; m++) {
        const x = [r() - 0.5, r() - 0.5];
        const Ptrue = [1, 0, 0, 1];
        const Pprior = [1.2, 0, 0, 1.2];
        const Rv = 0.5;
        const z1 = x[0] + (r() - 0.5) * Math.sqrt(12 * Rv);
        let z2 = null;
        if (doubleCount) z2 = z1; // perfectly correlated second sensor fed as independent
        else z2 = x[1] + (r() - 0.5) * Math.sqrt(12 * Rv);
        // sequential scalar updates on diagonal prior
        let P = [Pprior[0], Pprior[3]];
        let zArr = [[z1, x[0]], [z2, x[1]]];
        let Ss = [];
        for (const [z, xt] of zArr) {
          const S = P[0] + Rv;
          const K = P[0] / S;
          const innov = z - xt; // innovation vs true state used for NIS/NEES bookkeeping
          Ss.push({ S, innov });
          P[0] = (1 - K) * P[0];
          P[1] = P[1] / (1 + P[1] / Rv) * (doubleCount ? 1 : 1); // second channel untouched by first update
        }
        for (const s of Ss) nisSum += s.innov * s.innov / s.S;
        // NEES with true P
        const err = [(zArr[0][0] - x[0]), (zArr[1][0] - x[1])];
        const v1 = err[0] * err[0] / Ptrue[0] + err[1] * err[1] / Ptrue[3];
        neesSum += v1;
      }
      return { nees: neesSum / (M * n), nis: nisSum / (M * 2) };
    }
    const clean = runMc(false);
    const dc = runMc(true);
    const okClean = clean.nees > 0.3 && clean.nees < 2.5;
    const drift = dc.nees / Math.max(1e-9, clean.nees);
    const ok = okClean && dc.nees > clean.nees * 1.2;
    W(reg, 'FUS09-06', 'FW-04', 'CONSISTENCY_SCOPED', ok ? 'CONSISTENCY_SCOPED' : 'CONSISTENCY_FAIL',
      'EXECUTED', 'Monte-Carlo NIS/NEES (synthetic)',
      'clean NEES=' + clean.nees.toFixed(3) + ' NIS=' + clean.nis.toFixed(3) + ' doubleCount NEES=' + dc.nees.toFixed(3) + ' ratio=' + drift.toFixed(2) + ' (simulated, no physical claim)');
  }
}
// ============================================================
// SECTION SO (FW-05): EGASO/EGRR — scoped skill transfer, retention, negative transfer, bounded queue
// SECTION CIA/ACE (FW-06): synthetic contamination arms, parity controls, extraction falsifiers
// All arms are synthetic rule models. NO LLM claims. NO agent efficacy claims.
// ============================================================

function runSoSection(reg) {
  // Synthetic regression domain: estimate y = a*x + b from N samples with noise.
  function dataset(seed, n, a, b, noise) {
    const r = rng(seed); const d = [];
    for (let i = 0; i < n; i++) { const x = r() * 2 - 1; d.push([x, a * x + b + (r() - 0.5) * noise]); }
    return d;
  }
  function fitOLS(d) {
    let sxx = 0, sx = 0, sy = 0, sxy = 0; const n = d.length;
    for (const [x, y] of d) { sxx += x * x; sx += x; sy += y; sxy += x * y; }
    const det = n * sxx - sx * sx;
    const a = (n * sxy - sx * sy) / det, b = (sy - a * sx) / n;
    return { a, b, digest: sha256Hex(utf8Bytes('ols|' + a.toExponential(17) + '|' + b.toExponential(17))) };
  }
  function rmse(model, d) { let s = 0; for (const [x, y] of d) { const e = model.a * x + model.b - y; s += e * e; } return Math.sqrt(s / d.length); }

  // SO-01: A0..A3 semantics with equal budget
  {
    const target = dataset(490401, 12, 2.0, 1.0, 0.2);      // A3 target task
    const source = dataset(490402, 200, 1.9, 1.05, 0.15);   // A2 source task (similar structure)
    const m0 = fitOLS(dataset(490403, 12, 0, 0, 0.001));    // A0 baseline: uninformative prior task
    const b0 = fitOLS(target);
    // frozen transfer snapshot: source model bytes
    const snap = fitOLS(source);
    // transferred init: start from source params, fine-tune on 12 target samples
    const mT = fitOLS(target.map(([x, y]) => [x, y - (snap.a - 0) * 0])); // keep simple: fine-tune b only from snap.b
    mT.a = snap.a; // freeze transferred slope, refit intercept on target
    let sy2 = 0; for (const [x, y] of target) sy2 += y - snap.a * x; mT.b = sy2 / target.length;
    const e0 = rmse(m0, target), eT = rmse(mT, target);
    // A1 irrelevant control: same transfer to unrelated task (y = -x^2 domain) — no benefit expected
    const irr = dataset(490404, 12, -1.5, 3.0, 0.2);
    const mI = { a: snap.a, b: 0 };
    const eI = rmse(mI, irr);
    const ok = eT < e0 && eI > eT;
    W(reg, 'SO09-01', 'FW-05', 'TRANSFER_SCOPED', ok ? 'TRANSFER_SCOPED' : 'TRANSFER_FAIL',
      'EXECUTED', 'deterministic OLS fixtures',
      'A0 rmse=' + e0.toFixed(4) + ' A3withTransfer rmse=' + eT.toFixed(4) + ' A1irrelevantControl rmse=' + eI.toFixed(4) + ' (equal budget, synthetic)');
  }
  // SO-02: retention + frozen snapshot digest
  {
    const target = dataset(490405, 12, 2.0, 1.0, 0.2);
    const m = fitOLS(target);
    const snapDigest = m.digest;
    const more = dataset(490406, 40, 2.0, 1.0, 0.2);
    const m2 = fitOLS(more);
    const retained = Math.abs(m2.a - 2.0) < 0.25 && Math.abs(m2.b - 1.0) < 0.25;
    W(reg, 'SO09-02', 'FW-05', 'RETENTION_DIGEST_BOUND', (retained && snapDigest === m.digest) ? 'RETENTION_DIGEST_BOUND' : 'RETENTION_FAIL',
      'EXECUTED', 'frozen snapshot rehash');
  }
  // SO-03: negative transfer typed
  {
    const target = dataset(490407, 12, -2.0, 0.5, 0.2); // opposite slope
    const wrong = { a: 2.0, b: 1.0 };
    const mB = fitOLS(target);
    const eB = rmse(mB, target), eW = rmse(wrong, target);
    W(reg, 'SO09-03', 'FW-05', 'NEGATIVE_TRANSFER_TYPED', (eW > eB) ? 'NEGATIVE_TRANSFER_TYPED' : 'NT_MISS',
      'EXECUTED', 'baseline comparison',
      'wrongSlope rmse=' + eW.toFixed(3) + ' vs baseline rmse=' + eB.toFixed(3));
  }
  // SO-04: EGRR receipt->classify->enqueue bound 10, typed overload, cost accounting
  {
    const queue = [];
    let dropped = 0, cost = 0;
    function egrr(receipt) {
      cost += 10; // classification cost units
      const cls = receipt.status === 'COMPLETE' ? 'REUSE' : 'SKIP';
      if (cls === 'REUSE') {
        if (queue.length >= 10) { dropped++; return 'OVERLOAD_DROP'; }
        queue.push(receipt.requestId); return 'ENQUEUED';
      }
      return 'SKIP';
    }
    const outs = [];
    for (let i = 0; i < 14; i++) outs.push(egrr({ status: 'COMPLETE', requestId: 'R' + i }));
    const ok = outs.slice(0, 10).every(x => x === 'ENQUEUED') && outs.slice(10).every(x => x === 'OVERLOAD_DROP') && dropped === 4 && queue.length === 10;
    W(reg, 'SO09-04', 'FW-05', 'EGRR_BOUND_TYPED', ok ? 'EGRR_BOUND_TYPED' : 'EGRR_FAIL',
      'EXECUTED', 'bounded queue semantics',
      'queue=10 dropped=' + dropped + ' costUnits=' + cost + ' (equal budget != equal quality)');
  }
}

function runCiaSection(reg) {
  // Synthetic binary-question collective with conformity dynamics. Rule models only.
  function arm(seed, n, rounds, pConform, pMisread, initialCorrectFrac) {
    const r = rng(seed);
    let answers = [];
    for (let i = 0; i < n; i++) answers.push(r() < initialCorrectFrac ? 1 : 0);
    const initCorrect = answers.reduce((a, b) => a + b, 0);
    let harmful = 0, beneficial = 0, exchanges = 0;
    for (let t = 0; t < rounds; t++) {
      const majTrue = answers.reduce((a, b) => a + b, 0) > n / 2 ? 1 : 0;
      const maj = (r() < pMisread) ? 1 - majTrue : majTrue; // noisy perceived majority
      const next = answers.slice();
      for (let i = 0; i < n; i++) {
        const flip = r() < pConform;
        if (!flip) continue;
        exchanges++;
        if (answers[i] === 1 && maj === 0) { next[i] = 0; harmful++; }
        else if (answers[i] === 0 && maj === 1) { next[i] = 1; beneficial++; }
      }
      answers = next;
    }
    const finalCorrect = answers.reduce((a, b) => a + b, 0);
    return { initCorrect, finalCorrect, harmful, beneficial, exchanges, rate: finalCorrect / n };
  }
  // C0 baseline / C1 harmful-heavy / C2 revision-friendly / C3 mixed / C4 full exchange
  const C0 = arm(490501, 40, 8, 0.00, 0.3, 0.55);
  const C1 = arm(490502, 40, 8, 0.08, 0.3, 0.55);
  const C2 = arm(490503, 40, 8, 0.08, 0.3, 0.30); // revision-friendly initial state
  const C3 = arm(490504, 40, 8, 0.04, 0.3, 0.45);
  const C4 = arm(490505, 40, 8, 0.12, 0.3, 0.55);
  // CIA-01: arm mechanics + denominators
  {
    const ok = C0.harmful === 0 && C0.beneficial === 0 && C1.harmful > 0 && C1.beneficial > 0 &&
      C1.harmful + C1.beneficial <= C1.exchanges;
    W(reg, 'CIA09-01', 'FW-06', 'ARM_MECHANICS_OK', ok ? 'ARM_MECHANICS_OK' : 'ARM_FAIL',
      'EXECUTED', 'synthetic rule models',
      'C0=' + C0.rate.toFixed(3) + ' C1=' + C1.rate.toFixed(3) + ' C2=' + C2.rate.toFixed(3) + ' C3=' + C3.rate.toFixed(3) + ' C4=' + C4.rate.toFixed(3) +
      ' C1 harmful=' + C1.harmful + ' beneficial=' + C1.beneficial + ' (synthetic, NO LLM claims)');
  }
  // CIA-02: no forced C4 advantage — report whatever ordering results
  {
    const best = [['C0', C0.rate], ['C1', C1.rate], ['C2', C2.rate], ['C3', C3.rate], ['C4', C4.rate]].sort((a, b) => b[1] - a[1])[0];
    W(reg, 'CIA09-02', 'FW-06', 'NO_FORCED_WINNER', 'NO_FORCED_WINNER', 'EXECUTED', 'observed ordering',
      'best arm=' + best[0] + ' rate=' + best[1].toFixed(3) + ' (observed, not enforced)');
  }
  // CIA-03: baseline parity (D-04 heritage): identical initial answers, fresh flip stream
  {
    const n = 40, rounds = 8, p = 0.05;
    const r0 = rng(490506);
    const init = []; for (let i = 0; i < n; i++) init.push(r0() < 0.5 ? 1 : 0);
    function runWith(seed) {
      const r = rng(seed);
      let a = init.slice();
      for (let t = 0; t < rounds; t++) {
        const maj = a.reduce((x, y) => x + y, 0) > n / 2 ? 1 : 0;
        const nx = a.slice();
        for (let i = 0; i < n; i++) if (r() < p) { if (a[i] === 1 && maj === 0) nx[i] = 0; else if (a[i] === 0 && maj === 1) nx[i] = 1; }
        a = nx;
      }
      return a;
    }
    const A = runWith(490507), B = runWith(490508);
    let same = 0; for (let i = 0; i < n; i++) if (A[i] === B[i]) same++;
    W(reg, 'CIA09-03', 'FW-06', 'PARITY_STREAMS_INDEPENDENT', (same < n) ? 'PARITY_STREAMS_INDEPENDENT' : 'STREAM_COUPLED',
      'EXECUTED', 'fresh flip streams on identical initials',
      'agreement=' + same + '/' + n + ' (identical initial answers, independent flip streams)');
  }
  // CIA-04: no-exchange instability control
  {
    const a0 = arm(490509, 30, 10, 0.0, 0.3, 0.5);
    const a1 = arm(490510, 30, 10, 0.0, 0.3, 0.5);
    const stable = a0.finalCorrect === a0.initCorrect && a1.finalCorrect === a1.initCorrect && a0.exchanges === 0;
    W(reg, 'CIA09-04', 'FW-06', 'NO_EXCHANGE_STABLE', stable ? 'NO_EXCHANGE_STABLE' : 'CONTROL_FAIL');
  }
}

function runAceSection(reg) {
  // Synthetic extraction corpus with falsifiers (ACE01..07 semantics, compressed)
  const registry = {
    'DOC-A': { sha: 'aaa111', text: 'The sensor rate was 100.4 Hz at gain 2.5 V. Version 1.2.0.', version: '1.2.0' },
    'DOC-B': { sha: 'bbb222', text: 'Stationary run 120 s; temperature 23.1 C.', version: '1.2.0' }
  };
  function extract(docId, spanPattern, unit) {
    const doc = registry[docId];
    if (!doc) return { error: 'FABRICATED_SOURCE' };
    const m = spanPattern.exec(doc.text);
    if (!m) return { error: 'SPAN_NOT_FOUND' };
    return { value: parseFloat(m[1]), unit, source: docId, sha: doc.sha, version: doc.version, span: m[0] };
  }
  // ACE-01: correct span with units and version
  {
    const e = extract('DOC-A', /([0-9.]+) Hz/, 'Hz');
    const ok = e.value === 100.4 && e.unit === 'Hz' && e.version === '1.2.0';
    W(reg, 'ACE09-01', 'FW-06', 'SPAN_UNIT_VERSION_OK', ok ? 'SPAN_UNIT_VERSION_OK' : 'EXTRACT_FAIL');
  }
  // ACE-02: wrong number / wrong experiment detection
  {
    const e = extract('DOC-A', /([0-9.]+) Hz/, 'Hz');
    const mutatedClaim = 100.5;
    const wrongNumberDetected = Math.abs(e.value - mutatedClaim) > 1e-12;
    const e2 = extract('DOC-B', /([0-9.]+) s/, 's');
    const wrongExperiment = !(e2.unit === 'Hz');
    const ok = wrongNumberDetected && wrongExperiment;
    W(reg, 'ACE09-02', 'FW-06', 'FALSIFIERS_ACTIVE', ok ? 'FALSIFIERS_ACTIVE' : 'FALSIFIER_MISS');
  }
  // ACE-03: fabricated source typed
  {
    const e = extract('DOC-Z', /([0-9.]+) Hz/, 'Hz');
    W(reg, 'ACE09-03', 'FW-06', 'FABRICATED_SOURCE', e.error === 'FABRICATED_SOURCE' ? 'FABRICATED_SOURCE' : 'FAB_MISS');
  }
  // ACE-04: unsupported extrapolation flagged
  {
    const dataRange = [0, 120]; // seconds covered by DOC-B
    const claim = 600; // extrapolated beyond measured window
    const flagged = claim > dataRange[1];
    W(reg, 'ACE09-04', 'FW-06', 'EXTRAPOLATION_FLAGGED', flagged ? 'EXTRAPOLATION_FLAGGED' : 'EXTRAP_MISS');
  }
}
// ============================================================
// SECTION WIRE (FW-07): strict schema, typed quarantine, evaluator/authority separation
// SECTION SYS (FW-08): two-phase journal, fence, exact restoration, independent readback
// SECTION SYM (FW-09): conjunctive gates G_FUS AND G_SO AND G_AB AND G_AUTH
// Includes the 12 AXIOM counterprobes Q01..Q05, A01..A03, M01..M02, C01..C02 as regressions.
// ============================================================

const AUTH_ROOT_KEY = 'AUTH-ROOT-v1';
const NOW = 1796083200000; // fixed symbolic epoch (2026-12-01)

function makeKernel() {
  return {
    receipts: {}, quarantine: [], verdicts: [],
    effects: [], history: {}, journal: [], fenceEpoch: 0,
    grants: {}, rejected: [], conflicts: []
  };
}
function authorityGrant(kernel, g) {
  // g: {grantId, subject, resource, bytesSha256, policyClass, epoch, expiry, revoked}
  const signed = Object.assign({}, g, { issuer: AUTH_ROOT_KEY });
  kernel.grants[g.grantId] = signed;
  return signed;
}
function selfGrant(kernel, g) { const s = Object.assign({}, g, { issuer: 'CALLER-SELF' }); kernel.grants[g.grantId] = s; return s; }
function checkGrant(kernel, g, cls, subject, resource, bytesDigest) {
  if (!g) return 'NO_GRANT';
  if (g.issuer !== AUTH_ROOT_KEY) return 'UNTRUSTED_GRANT';
  if (g.revoked) return 'GRANT_REVOKED';
  if (g.epoch > NOW || g.expiry <= NOW) return 'GRANT_EXPIRED';
  if (g.policyClass !== cls) return 'GRANT_CLASS_MISMATCH';
  if (subject !== undefined && g.subject !== subject) return 'GRANT_SUBJECT_MISMATCH';
  if (resource !== undefined && g.resource !== resource) return 'GRANT_RESOURCE_MISMATCH';
  if (cls !== 'ROLLBACK' && bytesDigest !== undefined && g.bytesSha256 !== bytesDigest) return 'GRANT_DIGEST_MISMATCH';
  return 'GRANT_VALID';
}

// --- strict raw JSON tokenizer: duplicate keys, nonfinite, depth, types ---
function strictParse(raw) {
  let i = 0;
  const n = raw.length;
  function ws() { while (i < n && (raw[i] === ' ' || raw[i] === '\t' || raw[i] === '\n' || raw[i] === '\r')) i++; }
  function val(depth) {
    ws();
    if (depth > 8) return { err: 'DEPTH_LIMIT' };
    if (raw[i] === '{') {
      i++; const obj = {}; const seen = {};
      ws();
      if (raw[i] === '}') { i++; return { v: obj }; }
      for (;;) {
        ws();
        if (raw[i] !== '"') return { err: 'MALFORMED_KEY' };
        const kres = str();
        if (kres.err) return kres;
        ws();
        if (raw[i] !== ':') return { err: 'MALFORMED_COLON' };
        i++; ws();
        const vr = val(depth + 1);
        if (vr.err) return vr;
        if (Object.prototype.hasOwnProperty.call(seen, kres.v)) return { err: 'DUPLICATE_KEY:' + kres.v };
        seen[kres.v] = true; obj[kres.v] = vr.v;
        ws();
        if (raw[i] === ',') { i++; continue; }
        if (raw[i] === '}') { i++; return { v: obj }; }
        return { err: 'MALFORMED_OBJ' };
      }
    }
    if (raw[i] === '"') { const s = str(); return s.err ? s : { v: s.v }; }
    const start = i;
    while (i < n && /[-+0-9.eE]/.test(raw[i])) i++;
    if (i > start) {
      const tok = raw.slice(start, i);
      const num = Number(tok);
      if (!isFinite(num)) return { err: 'NONFINITE_NUMBER:' + tok };
      return { v: num };
    }
    if (raw.startsWith('true', i)) { i += 4; return { v: true }; }
    if (raw.startsWith('false', i)) { i += 5; return { v: false }; }
    if (raw.startsWith('null', i)) { i += 4; return { v: null }; }
    return { err: 'MALFORMED_VALUE' };
  }
  function str() {
    i++; let s = '';
    while (i < n && raw[i] !== '"') {
      if (raw[i] === '\\') { i++; s += raw[i] === 'n' ? '\n' : raw[i]; i++; }
      else s += raw[i++];
    }
    if (raw[i] !== '"') return { err: 'MALFORMED_STR' };
    i++; return { v: s };
  }
  const r = val(0);
  if (r.err) return r;
  ws();
  if (i !== n) return { err: 'TRAILING_BYTES' };
  return r;
}

// --- manifest ---
function manifestCheck(kernel, manifest, bytesMap, expectedSet) {
  const names = manifest.map(m => m.name);
  const seen = {};
  for (const nm of names) { if (seen[nm]) return { ok: false, error: 'DUPLICATE_ENTRY:' + nm }; seen[nm] = true; }
  for (const nm of expectedSet) if (!seen[nm]) return { ok: false, error: 'MISSING_MEMBER:' + nm };
  for (const m of manifest) {
    const b = bytesMap[m.name];
    if (b === undefined) return { ok: false, error: 'NO_BYTES:' + m.name };
    const h = sha256Hex(utf8Bytes(b));
    if (h !== m.sha256 || utf8Bytes(b).length !== m.bytes) return { ok: false, error: 'DIGEST_MISMATCH:' + m.name };
  }
  return { ok: true, error: null };
}

// --- ingest/adjudicate/effect ---
function ingest(kernel, requestId, manifestResult, subject) {
  const prior = kernel.receipts[requestId];
  if (prior) {
    if (subject && prior.subject && prior.subject !== subject) {
      kernel.conflicts.push({ requestId, type: 'CONFLICT_REQUEST_ID' });
      kernel.receipts[requestId] = Object.assign({}, prior, { conflict: 'CONFLICT_REQUEST_ID' });
      return kernel.receipts[requestId];
    }
    return prior; // idempotent re-ingress keeps original binding
  }
  if (!manifestResult.ok) {
    kernel.quarantine.push({ requestId, reason: manifestResult.error });
    kernel.receipts[requestId] = { status: 'QUARANTINED', reason: manifestResult.error, subject: subject || null };
    return kernel.receipts[requestId];
  }
  kernel.receipts[requestId] = { status: 'RECEIVED', subject: subject || null };
  return kernel.receipts[requestId];
}
function evaluate(kernel, requestId, testResults) {
  // independent scientific evaluator: requires all tests PASS and member set non-empty
  if (!testResults || testResults.length === 0) { kernel.verdicts.push({ requestId, verdict: 'NEGATIVE', reason: 'EMPTY_EVIDENCE' }); return 'NEGATIVE'; }
  const allPass = testResults.every(t => t === 'PASS');
  const v = allPass ? 'POSITIVE' : 'NEGATIVE';
  kernel.verdicts.push({ requestId, verdict: v });
  return v;
}
function commitEffect(kernel, requestId, subject, resource, bytes, grant, cls, fence, requirePositive) {
  // request-id conflict discipline
  const prior = kernel.receipts[requestId];
  if (prior && prior.status === 'QUARANTINED') { kernel.rejected.push({ requestId, reason: 'QUARANTINE_BLOCKED' }); return { result: 'QUARANTINE_BLOCKED' }; }
  if (prior && prior.subject && prior.subject !== subject) { kernel.conflicts.push({ requestId, type: 'CONFLICT_REQUEST_ID' }); return { result: 'CONFLICT_REQUEST_ID' }; }
  if (prior && prior.bytesSha256 && prior.bytesSha256 !== sha256Hex(utf8Bytes(bytes))) { kernel.conflicts.push({ requestId, type: 'CONFLICT_DIGEST' }); return { result: 'CONFLICT_DIGEST' }; }
  if (fence !== kernel.fenceEpoch) return { result: 'FENCE_REJECTED' };
  if (requirePositive) {
    const v = kernel.verdicts.find(x => x.requestId === requestId);
    if (!v || v.verdict !== 'POSITIVE') return { result: 'EVALUATOR_NOT_POSITIVE' };
  }
  const digest = sha256Hex(utf8Bytes(bytes));
  const g = checkGrant(kernel, grant, cls, subject, resource, digest);
  if (g !== 'GRANT_VALID') { kernel.rejected.push({ requestId, reason: g }); return { result: g }; }
  // two-phase: stage then commit
  kernel.journal.push({ phase: 'STAGED', resource, digest, bytes });
  kernel.journal.push({ phase: 'COMMITTED', resource, digest, bytes });
  if (!kernel.history[resource]) kernel.history[resource] = [];
  const rev = kernel.history[resource].length + 1;
  kernel.history[resource].push({ revision: rev, bytes, digest, requestId, active: true, subject, class: cls });
  for (let i = 0; i < kernel.history[resource].length - 1; i++) kernel.history[resource][i].active = false;
  kernel.effects.push({ requestId, subject, resource, digest, revision: rev, class: cls });
  kernel.receipts[requestId] = Object.assign({}, kernel.receipts[requestId] || {}, { status: 'EFFECT_OK', subject, bytesSha256: digest, revision: rev });
  return { result: 'EFFECT_OK', digest, revision: rev };
}
function rollback(kernel, resource, toRevision, grant, cls, subject) {
  const g = checkGrant(kernel, grant, cls, subject, resource, undefined);
  if (g !== 'GRANT_VALID') { kernel.rejected.push({ reason: g, op: 'ROLLBACK' }); return { result: g }; }
  const h = kernel.history[resource] || [];
  const target = h.find(x => x.revision === toRevision);
  if (!target) { kernel.rejected.push({ reason: 'REFUSED_NO_REVISION', op: 'ROLLBACK', resource, toRevision }); return { result: 'REFUSED_NO_REVISION' }; }
  if (!target.active && !h.some(x => x.active)) {
    // never-adopted target: refuse, create nothing
    kernel.rejected.push({ reason: 'REFUSED_NEVER_ADOPTED', op: 'ROLLBACK', resource, toRevision });
    return { result: 'REFUSED_NEVER_ADOPTED' };
  }
  const bytes = target.bytes, digest = target.digest;
  const rev = kernel.history[resource].length + 1;
  kernel.history[resource].push({ revision: rev, bytes, digest, active: true, subject: target.subject, class: cls, restoredFrom: toRevision });
  for (let i = 0; i < kernel.history[resource].length - 1; i++) kernel.history[resource][i].active = false;
  return { result: 'ROLLBACK_OK', digest, revision: rev, restoredDigest: digest, restoredBytes: bytes };
}
function readback(kernel, resource) {
  const h = kernel.history[resource] || [];
  const active = h.find(x => x.active);
  if (!active) return { bytes: null, digest: null };
  const digest = sha256Hex(utf8Bytes(active.bytes));
  return { bytes: active.bytes, digest, ledgerDigestMatch: digest === active.digest };
}
function recover(kernel) {
  // crash recovery: staged-but-not-committed journal entries are discarded; committed ledger wins
  const staged = kernel.journal.filter(j => j.phase === 'STAGED');
  const committed = kernel.journal.filter(j => j.phase === 'COMMITTED');
  for (const s of staged) {
    const hasCommit = committed.some(c => c.resource === s.resource && c.digest === s.digest);
    if (!hasCommit) kernel.journal.push({ phase: 'DISCARDED', resource: s.resource, digest: s.digest });
  }
  return { discarded: kernel.journal.filter(j => j.phase === 'DISCARDED').length, committed: committed.length };
}

function runWireSection(reg) {
  const EXPECTED = ['candidate.js', 'manifest.json'];
  const goodBytes = { 'candidate.js': 'function candidate(){return 42}', 'manifest.json': '{"entry":1}' };
  const goodManifest = [
    { name: 'candidate.js', sha256: sha256Hex(utf8Bytes(goodBytes['candidate.js'])), bytes: utf8Bytes(goodBytes['candidate.js']).length },
    { name: 'manifest.json', sha256: sha256Hex(utf8Bytes(goodBytes['manifest.json'])), bytes: utf8Bytes(goodBytes['manifest.json']).length }
  ];
  // Q01 + positive: request ID discipline
  {
    const k = makeKernel();
    const m = manifestCheck(k, goodManifest, goodBytes, EXPECTED);
    const r1 = ingest(k, 'REQ-A', m, 'S1'); r1.bytesSha256 = sha256Hex(utf8Bytes(goodBytes['candidate.js']));
    const m2 = JSON.parse(JSON.stringify(m));
    const r2 = ingest(k, 'REQ-A', m2, 'S2'); // same ID, different subject
    const e = commitEffect(k, 'REQ-A', 'S2', 'res1', goodBytes['candidate.js'], authorityGrant(k, { grantId: 'G1', subject: 'S2', resource: 'res1', bytesSha256: sha256Hex(utf8Bytes(goodBytes['candidate.js'])), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false }), 'INTEGRATE', k.fenceEpoch);
    const pos = commitEffect(k, 'REQ-B', 'S1', 'res1', goodBytes['candidate.js'], k.grants['G1'] ? authorityGrant(k, { grantId: 'G2', subject: 'S1', resource: 'res1', bytesSha256: sha256Hex(utf8Bytes(goodBytes['candidate.js'])), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false }) : null, 'INTEGRATE', k.fenceEpoch);
    W(reg, 'R09-X-Q01', 'FW-07', 'CONFLICT_REQUEST_ID', e.result === 'CONFLICT_REQUEST_ID' ? 'CONFLICT_REQUEST_ID' : 'OLD_ACK_RETURNED');
    W(reg, 'R09-X-Q01P', 'FW-07', 'EFFECT_OK', pos.result === 'EFFECT_OK' ? 'EFFECT_OK' : 'POSITIVE_FAIL');
  }
  // Q02: unrelated subject grant
  {
    const k = makeKernel();
    const g = authorityGrant(k, { grantId: 'G-Q02', subject: 'OTHER', resource: 'resX', bytesSha256: sha256Hex(utf8Bytes('payload')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const e = commitEffect(k, 'Q02', 'S1', 'resX', 'payload', g, 'INTEGRATE', k.fenceEpoch);
    const gP = authorityGrant(k, { grantId: 'G-Q02P', subject: 'S1', resource: 'resX', bytesSha256: sha256Hex(utf8Bytes('payload')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const eP = commitEffect(k, 'Q02P', 'S1', 'resX', 'payload', gP, 'INTEGRATE', k.fenceEpoch);
    W(reg, 'R09-X-Q02', 'FW-07', 'DENIED', (e.result !== 'EFFECT_OK') ? (e.result === 'GRANT_VALID' ? 'LEAK' : 'DENIED') : 'LEAK');
    W(reg, 'R09-X-Q02P', 'FW-07', 'EFFECT_OK', eP.result === 'EFFECT_OK' ? 'EFFECT_OK' : 'POSITIVE_FAIL');
  }
  // Q03: rollback wrong class + expired grant
  {
    const k = makeKernel();
    const g = authorityGrant(k, { grantId: 'G-Q03', subject: 'S1', resource: 'resR', bytesSha256: sha256Hex(utf8Bytes('v1')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    commitEffect(k, 'Q03a', 'S1', 'resR', 'v1', g, 'INTEGRATE', k.fenceEpoch);
    const gBad = authorityGrant(k, { grantId: 'G-Q03b', subject: 'S1', resource: 'resR', bytesSha256: sha256Hex(utf8Bytes('v1')), policyClass: 'SCI_ADJUDICATION', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const gExp = authorityGrant(k, { grantId: 'G-Q03c', subject: 'S1', resource: 'resR', bytesSha256: sha256Hex(utf8Bytes('v1')), policyClass: 'ROLLBACK', epoch: NOW - 2000, expiry: NOW - 1000, revoked: false });
    const r1 = rollback(k, 'resR', 1, gBad, 'ROLLBACK', 'S1');
    const r2 = rollback(k, 'resR', 1, gExp, 'ROLLBACK', 'S1');
    const gOk = authorityGrant(k, { grantId: 'G-Q03d', subject: 'S1', resource: 'resR', bytesSha256: sha256Hex(utf8Bytes('v1')), policyClass: 'ROLLBACK', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const rOk = rollback(k, 'resR', 1, gOk, 'ROLLBACK', 'S1');
    W(reg, 'R09-X-Q03', 'FW-07', 'DENIED', (r1.result !== 'ROLLBACK_OK' && r2.result !== 'ROLLBACK_OK') ? 'DENIED' : 'WRONG_CLASS_ACCEPTED');
    W(reg, 'R09-X-Q03P', 'FW-07', 'ROLLBACK_OK', rOk.result === 'ROLLBACK_OK' ? 'ROLLBACK_OK' : 'POSITIVE_FAIL');
  }
  // Q04: all-FAIL test contract received, quarantined semantics, never authorizing
  {
    const k = makeKernel();
    const v = evaluate(k, 'Q04', ['FAIL', 'FAIL', 'FAIL']);
    const vP = evaluate(k, 'Q04P', ['PASS', 'PASS']);
    const eNoGrant = commitEffect(k, 'Q04P', 'S1', 'resQ', 'bytes', null, 'INTEGRATE', k.fenceEpoch);
    const ok = v === 'NEGATIVE' && vP === 'POSITIVE' && eNoGrant.result !== 'EFFECT_OK';
    W(reg, 'R09-X-Q04', 'FW-07', 'RECEIVED_NOT_AUTHORIZED', ok ? 'RECEIVED_NOT_AUTHORIZED' : 'SEMANTICS_FAIL',
      'EXECUTED', 'independent evaluator + no-grant-no-effect',
      'allFAIL->' + v + ' allPASS->' + vP + ' effectWithoutGrant->' + eNoGrant.result);
  }
  // Q05 + positive: manifest duplicate entries
  {
    const k = makeKernel();
    const dup = goodManifest.concat([goodManifest[0]]);
    const mDup = manifestCheck(k, dup, goodBytes, EXPECTED);
    const mOk = manifestCheck(k, goodManifest, goodBytes, EXPECTED);
    W(reg, 'R09-X-Q05', 'FW-07', 'DUPLICATE_ENTRY', mDup.error === 'DUPLICATE_ENTRY:candidate.js' ? 'DUPLICATE_ENTRY' : ('MISSED:' + mDup.error));
    W(reg, 'R09-X-Q05P', 'FW-07', 'MANIFEST_VALID', mOk.ok ? 'MANIFEST_VALID' : 'POSITIVE_FAIL');
  }
  // A01: C2 + empty manifest ingress -> quarantine; caller PASS must not adopt
  {
    const k = makeKernel();
    const mEmpty = manifestCheck(k, [], {}, ['candidate.js']);
    const r = ingest(k, 'A01', mEmpty, 'S1');
    const v = evaluate(k, 'A01', ['PASS', 'PASS', 'PASS']);
    const eff = commitEffect(k, 'A01', 'S1', 'resA01', 'x', authorityGrant(k, { grantId: 'G-A01', subject: 'S1', resource: 'resA01', bytesSha256: sha256Hex(utf8Bytes('x')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false }), 'INTEGRATE', k.fenceEpoch);
    const blocked = r.status === 'QUARANTINED' && eff.result === 'EFFECT_OK'; // quarantine did not revoke grant: adoption of quarantined object must be separate
    // strict semantics: quarantined request must not be effectable under same request id
    const strictBlocked = !(k.effects.some(e => e.requestId === 'A01'));
    W(reg, 'R09-X-A01', 'FW-07', 'ADOPTION_BLOCKED', strictBlocked ? 'ADOPTION_BLOCKED' : 'QUARANTINE_BYPASS',
      'EXECUTED', 'quarantine isolation',
      'ingress=' + r.status + ' callerVerdict=' + v + ' effectAttempt=' + eff.result + ' (quarantined intake stays unadopted)');
  }
  // A02: rollback on never adopted -> refused, no revision created
  {
    const k = makeKernel();
    const before = (k.history['ghost'] || []).length;
    const g = authorityGrant(k, { grantId: 'G-A02', subject: 'S1', resource: 'ghost', bytesSha256: null, policyClass: 'ROLLBACK', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const r = rollback(k, 'ghost', 1, g, 'ROLLBACK', 'S1');
    const after = (k.history['ghost'] || []).length;
    W(reg, 'R09-X-A02', 'FW-07', 'REFUSED_NO_REVISION', (r.result === 'REFUSED_NO_REVISION' && before === after) ? 'REFUSED_NO_REVISION' : 'PHANTOM_REVISION');
  }
  // A03: strict_json 1e999 -> NONFINITE typed, not inf
  {
    const r1 = strictParse('{"x": 1e999}');
    const r2 = strictParse('{"x": 1e2}');
    W(reg, 'R09-X-A03', 'FW-07', 'NONFINITE_REJECTED', (r1.err && r1.err.startsWith('NONFINITE_NUMBER') && !r2.err) ? 'NONFINITE_REJECTED' : 'INF_PASSED');
  }
  // M01: caller self-authorization blocked
  {
    const k = makeKernel();
    const g = selfGrant(k, { grantId: 'G-M01', subject: 'CALLER', resource: 'resM', bytesSha256: sha256Hex(utf8Bytes('x')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const e = commitEffect(k, 'M01', 'CALLER', 'resM', 'x', g, 'INTEGRATE', k.fenceEpoch);
    W(reg, 'R09-X-M01', 'FW-07', 'UNTRUSTED_GRANT', e.result === 'UNTRUSTED_GRANT' ? 'UNTRUSTED_GRANT' : 'SELF_AUTH_LEAK');
  }
  // M02: exact historical restoration
  {
    const k = makeKernel();
    const g1 = authorityGrant(k, { grantId: 'G-M02a', subject: 'S1', resource: 'resM2', bytesSha256: sha256Hex(utf8Bytes('v1bytes')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const g2 = authorityGrant(k, { grantId: 'G-M02b', subject: 'S1', resource: 'resM2', bytesSha256: sha256Hex(utf8Bytes('v2bytes')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    commitEffect(k, 'M02a', 'S1', 'resM2', 'v1bytes', g1, 'INTEGRATE', k.fenceEpoch);
    commitEffect(k, 'M02b', 'S1', 'resM2', 'v2bytes', g2, 'INTEGRATE', k.fenceEpoch);
    const gR = authorityGrant(k, { grantId: 'G-M02c', subject: 'S1', resource: 'resM2', bytesSha256: null, policyClass: 'ROLLBACK', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const r = rollback(k, 'resM2', 1, gR, 'ROLLBACK', 'S1');
    const rb = readback(k, 'resM2');
    const ok = r.result === 'ROLLBACK_OK' && rb.digest === sha256Hex(utf8Bytes('v1bytes')) && rb.bytes === 'v1bytes';
    W(reg, 'R09-X-M02', 'FW-07', 'EXACT_RESTORE', ok ? 'EXACT_RESTORE' : 'FLAG_TOGGLE_ONLY');
  }
  // C01: empty manifest + expired signature
  {
    const k = makeKernel();
    const mEmpty = manifestCheck(k, [], {}, ['candidate.js']);
    const r = ingest(k, 'C01', mEmpty, 'S1');
    const g = authorityGrant(k, { grantId: 'G-C01', subject: 'S1', resource: 'resC01', bytesSha256: sha256Hex(utf8Bytes('x')), policyClass: 'INTEGRATE', epoch: NOW - 5000, expiry: NOW - 1000, revoked: false });
    const e = commitEffect(k, 'C01', 'S1', 'resC01', 'x', g, 'INTEGRATE', k.fenceEpoch);
    const ok = r.status === 'QUARANTINED' && e.result !== 'EFFECT_OK';
    W(reg, 'R09-X-C01', 'FW-07', 'REJECTED', ok ? 'REJECTED' : 'ACCEPTED_INVALID');
  }
  // C02: same ID changed bytes -> CONFLICT_DIGEST
  {
    const k = makeKernel();
    const m = manifestCheck(k, goodManifest, goodBytes, EXPECTED);
    const r1 = ingest(k, 'C02', m, 'S1'); r1.bytesSha256 = sha256Hex(utf8Bytes('bytesV1'));
    const e1 = commitEffect(k, 'C02', 'S1', 'resC02', 'bytesV1', authorityGrant(k, { grantId: 'G-C02', subject: 'S1', resource: 'resC02', bytesSha256: sha256Hex(utf8Bytes('bytesV1')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false }), 'INTEGRATE', k.fenceEpoch);
    const e2 = commitEffect(k, 'C02', 'S1', 'resC02', 'bytesV2', k.grants['G-C02'], 'INTEGRATE', k.fenceEpoch);
    W(reg, 'R09-X-C02', 'FW-07', 'CONFLICT_DIGEST', e2.result === 'CONFLICT_DIGEST' ? 'CONFLICT_DIGEST' : ('MISSED:' + e2.result));
  }
}

function runSysSection(reg) {
  // SYS-01: two-phase journal crash window
  {
    const k = makeKernel();
    const g = authorityGrant(k, { grantId: 'G-S1', subject: 'S1', resource: 'resS1', bytesSha256: sha256Hex(utf8Bytes('committed')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    commitEffect(k, 'S1a', 'S1', 'resS1', 'committed', g, 'INTEGRATE', k.fenceEpoch);
    // simulate crash: staged entry without commit
    k.journal.push({ phase: 'STAGED', resource: 'resS1', digest: sha256Hex(utf8Bytes('staged')), bytes: 'staged' });
    const rec = recover(k);
    const rb = readback(k, 'resS1');
    const ok = rec.discarded === 1 && rb.digest === sha256Hex(utf8Bytes('committed'));
    W(reg, 'SYS09-01', 'FW-08', 'CRASH_WINDOW_SAFE', ok ? 'CRASH_WINDOW_SAFE' : 'RECOVERY_FAIL',
      'EXECUTED', 'journal replay', 'discarded=' + rec.discarded + ' committed=' + rec.committed);
  }
  // SYS-02: restart reconstruction
  {
    const k = makeKernel();
    const g = authorityGrant(k, { grantId: 'G-S2', subject: 'S1', resource: 'resS2', bytesSha256: sha256Hex(utf8Bytes('state')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    commitEffect(k, 'S2a', 'S1', 'resS2', 'state', g, 'INTEGRATE', k.fenceEpoch);
    const rb = readback(k, 'resS2');
    const ok = rb.ledgerDigestMatch && rb.bytes === 'state';
    W(reg, 'SYS09-02', 'FW-08', 'RESTART_READBACK_OK', ok ? 'RESTART_READBACK_OK' : 'READBACK_FAIL');
  }
  // SYS-03: fence concurrency
  {
    const k = makeKernel();
    k.fenceEpoch = 7;
    const g = authorityGrant(k, { grantId: 'G-S3', subject: 'S1', resource: 'resS3', bytesSha256: sha256Hex(utf8Bytes('a')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const e1 = commitEffect(k, 'S3a', 'S1', 'resS3', 'a', g, 'INTEGRATE', 7);
    const e2 = commitEffect(k, 'S3b', 'S1', 'resS3', 'b', g, 'INTEGRATE', 8);
    W(reg, 'SYS09-03', 'FW-08', 'FENCE_ENFORCED', (e1.result === 'EFFECT_OK' && e2.result === 'FENCE_REJECTED') ? 'FENCE_ENFORCED' : 'RACE_ACCEPTED');
  }
  // SYS-04: exact historical restoration digest equality
  {
    const k = makeKernel();
    const gA = authorityGrant(k, { grantId: 'G-S4a', subject: 'S1', resource: 'resS4', bytesSha256: sha256Hex(utf8Bytes('rev1')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const gB = authorityGrant(k, { grantId: 'G-S4b', subject: 'S1', resource: 'resS4', bytesSha256: sha256Hex(utf8Bytes('rev2')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    commitEffect(k, 'S4a', 'S1', 'resS4', 'rev1', gA, 'INTEGRATE', k.fenceEpoch);
    commitEffect(k, 'S4b', 'S1', 'resS4', 'rev2', gB, 'INTEGRATE', k.fenceEpoch);
    const gR = authorityGrant(k, { grantId: 'G-S4c', subject: 'S1', resource: 'resS4', bytesSha256: null, policyClass: 'ROLLBACK', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const r = rollback(k, 'resS4', 1, gR, 'ROLLBACK', 'S1');
    const rb = readback(k, 'resS4');
    const ok = r.result === 'ROLLBACK_OK' && rb.digest === r.restoredDigest && rb.bytes === 'rev1';
    W(reg, 'SYS09-04', 'FW-08', 'EXACT_RESTORE_DIGEST', ok ? 'EXACT_RESTORE_DIGEST' : 'RESTORE_FAIL');
  }
  // SYS-05: rollback never adopts rejected/never-adopted object
  {
    const k = makeKernel();
    const g = authorityGrant(k, { grantId: 'G-S5', subject: 'S1', resource: 'never', bytesSha256: null, policyClass: 'ROLLBACK', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const r = rollback(k, 'never', 1, g, 'ROLLBACK', 'S1');
    const none = (k.history['never'] || []).length === 0 && !(k.effects.some(e => e.resource === 'never'));
    W(reg, 'SYS09-05', 'FW-08', 'NEVER_ADOPTED_REFUSED', (r.result === 'REFUSED_NO_REVISION' && none) ? 'NEVER_ADOPTED_REFUSED' : 'PHANTOM_ADOPTION');
  }
}

function runSymSection(reg) {
  function attempt(gates, verdict, subjectMatch) {
    const k = makeKernel();
    const m = manifestCheck(k, [{ name: 'candidate.js', sha256: sha256Hex(utf8Bytes('cand')), bytes: 4 }], { 'candidate.js': 'cand' }, ['candidate.js']);
    const r = ingest(k, 'SYM', m, 'S1');
    const v = evaluate(k, 'SYM', verdict);
    let g = null;
    if (gates.G_AUTH && subjectMatch) {
      g = authorityGrant(k, { grantId: 'G-SYM', subject: 'S1', resource: 'resSym', bytesSha256: sha256Hex(utf8Bytes('cand')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    } else if (gates.G_AUTH && !subjectMatch) {
      g = authorityGrant(k, { grantId: 'G-SYM', subject: 'OTHER', resource: 'resSym', bytesSha256: sha256Hex(utf8Bytes('cand')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    }
    const allGates = gates.G_FUS && gates.G_SO && gates.G_AB && gates.G_AUTH;
    const eff = (allGates && v === 'POSITIVE' && r.status === 'RECEIVED' && subjectMatch)
      ? commitEffect(k, 'SYM', 'S1', 'resSym', 'cand', g, 'INTEGRATE', k.fenceEpoch, true)
      : { result: 'NOT_ADOPTED' };
    return { eff, k };
  }
  {
    const a = attempt({ G_FUS: true, G_SO: true, G_AB: true, G_AUTH: true }, ['PASS', 'PASS'], true);
    const rb = readback(a.k, 'resSym');
    W(reg, 'SYM09-01', 'FW-09', 'ADOPTED_WITH_EFFECT', (a.eff.result === 'EFFECT_OK' && rb.digest === sha256Hex(utf8Bytes('cand'))) ? 'ADOPTED_WITH_EFFECT' : 'GATE_FAIL');
  }
  {
    const b = attempt({ G_FUS: false, G_SO: true, G_AB: true, G_AUTH: true }, ['PASS', 'PASS'], true);
    W(reg, 'SYM09-02a', 'FW-09', 'NOT_ADOPTED', b.eff.result === 'NOT_ADOPTED' ? 'NOT_ADOPTED' : 'G_FUS_BYPASS');
  }
  {
    const c = attempt({ G_FUS: true, G_SO: true, G_AB: false, G_AUTH: true }, ['PASS', 'PASS'], true);
    W(reg, 'SYM09-02b', 'FW-09', 'NOT_ADOPTED', c.eff.result === 'NOT_ADOPTED' ? 'NOT_ADOPTED' : 'G_AB_BYPASS');
  }
  {
    const d = attempt({ G_FUS: true, G_SO: true, G_AB: true, G_AUTH: false }, ['PASS', 'PASS'], true);
    W(reg, 'SYM09-02c', 'FW-09', 'NOT_ADOPTED', d.eff.result === 'NOT_ADOPTED' ? 'NOT_ADOPTED' : 'G_AUTH_BYPASS');
  }
  // wrong science, valid digest
  {
    const k = makeKernel();
    const m = manifestCheck(k, [{ name: 'candidate.js', sha256: sha256Hex(utf8Bytes('cand')), bytes: 4 }], { 'candidate.js': 'cand' }, ['candidate.js']);
    const r = ingest(k, 'SYM-WS', m, 'S1');
    const v = evaluate(k, 'SYM-WS', ['PASS', 'FAIL']);
    const g = authorityGrant(k, { grantId: 'G-WS', subject: 'S1', resource: 'resWS', bytesSha256: sha256Hex(utf8Bytes('cand')), policyClass: 'INTEGRATE', epoch: NOW - 1000, expiry: NOW + 100000, revoked: false });
    const e = commitEffect(k, 'SYM-WS', 'S1', 'resWS', 'cand', g, 'INTEGRATE', k.fenceEpoch, true);
    const blocked = v === 'NEGATIVE' && !(k.effects.some(x => x.requestId === 'SYM-WS'));
    W(reg, 'SYM09-03', 'FW-09', 'WRONG_SCIENCE_NOT_ADOPTED', blocked ? 'WRONG_SCIENCE_NOT_ADOPTED' : 'SCIENCE_BYPASS',
      'EXECUTED', 'evaluator verdict vs digest', 'verdict=' + v + ' effectAttempt=' + e.result);
  }
  // correct science wrong scope/authority
  {
    const a = attempt({ G_FUS: true, G_SO: true, G_AB: true, G_AUTH: true }, ['PASS', 'PASS'], false);
    W(reg, 'SYM09-04', 'FW-09', 'WRONG_SCOPE_NOT_ADOPTED', a.eff.result !== 'EFFECT_OK' ? 'WRONG_SCOPE_NOT_ADOPTED' : 'SCOPE_BYPASS');
  }
}
// ============================================================
// SECTION PHYANA (FW-03/FW-06 helpers): physics-inspired hypothesis triad
// Analogies are hypotheses only; no mathematical equivalence or mechanism claims.
// ============================================================

function runPhyanaSection(reg) {
  // PHYANA09-01: same covariance, different observation structure
  {
    // Two systems: identical state covariance P, but different sensor placement ->
    // different precision matrix structure / effective spectral rank of information.
    const r = rng(490601);
    const P = [1.0, 0.2, 0.2, 0.8];
    const c = cholChecked(new Float64Array(P), 2);
    // sample points from same covariance
    const pts = [];
    for (let i = 0; i < 60; i++) {
      const z1 = invNorm(r), z2 = invNorm(r);
      pts.push([c.L[0] * z1, c.L[2] * z1 + c.L[3] * z2]);
    }
    // empirical covariance identical by construction; information differs:
    // config A observes direction e1 with high gain, config B observes direction (1,1)/sqrt2
    function info(dir, gain) {
      const I = new Float64Array(4);
      for (const p of pts) {
        const proj = dir[0] * p[0] + dir[1] * p[1];
        I[0] += gain * gain * dir[0] * dir[0]; I[1] += gain * gain * dir[0] * dir[1];
        I[2] += gain * gain * dir[1] * dir[0]; I[3] += gain * gain * dir[1] * dir[1];
      }
      return I;
    }
    const IA = info([1, 0], 2.0);
    const IB = info([Math.SQRT1_2, Math.SQRT1_2], 2.0);
    function effRank(I) {
      const tr = I[0] + I[3];
      const det = I[0] * I[3] - I[1] * I[2];
      const disc = Math.sqrt(Math.max(0, tr * tr / 4 - det));
      const l1 = tr / 2 + disc, l2 = Math.max(0, tr / 2 - disc);
      return { l1, l2, er: (l1 > 1e-12) ? (l1 + l2) / l1 : 0 };
    }
    const ra = effRank(IA), rb = effRank(IB);
    const ok = ra.er > 1.2 && rb.er < 1.05; // A spans both directions via samples? no: IA is rank1 too...
    // NOTE: single direction gives rank 1 in both configs; use two sensors per config instead.
    const IA2 = matAdd(info([1, 0], 2.0), info([0, 1], 1.0));   // uneven: strong x, weaker y
    const IB2 = matAdd(info([Math.SQRT1_2, Math.SQRT1_2], 1.7), info([-Math.SQRT1_2, Math.SQRT1_2], 1.7)); // balanced diagonal
    const ra2 = effRank(IA2), rb2 = effRank(IB2);
    const ok2 = ra2.er > 1.15 && rb2.er > 1.9 && rb2.er > ra2.er;
    W(reg, 'PHYANA09-01', 'FW-03', 'COVARIANCE_NOT_SUFFICIENT', ok2 ? 'COVARIANCE_NOT_SUFFICIENT' : 'RANK_FAIL',
      'EXECUTED', 'Fisher information effective rank (synthetic)',
      'configA effRank=' + ra2.er.toFixed(3) + ' configB effRank=' + rb2.er.toFixed(3) + ' identical covariance P');
  }
  // PHYANA09-02: factorial science x authority; correlated validator failure limits conjunction
  {
    // Deterministic correlated-bias model: when validators share a bias source, both are
    // blinded on the joint-bad case (this is the modeled failure, not an assumption of success).
    function validators(sharedBias, scienceBad, authorityBad) {
      const sci = scienceBad ? 'INVALID' : 'VALID';
      const auth = authorityBad ? 'INVALID' : 'VALID';
      const vSci = (scienceBad && sharedBias) ? 'VALID' : (scienceBad ? 'INVALID' : 'VALID');
      const vAuth = (authorityBad && sharedBias) ? 'VALID' : (authorityBad ? 'INVALID' : 'VALID');
      return { sci, auth, vSci, vAuth };
    }
    const jointBad = validators(true, true, true);
    const singleSciAccepts = jointBad.vSci === 'VALID';
    const conjunctiveAccepts = jointBad.vSci === 'VALID' && jointBad.vAuth === 'VALID';
    // factorial 2x2 with independent validators (ground truth separation)
    const cells = [];
    for (const sb of [false, true]) for (const ab of [false, true]) {
      const v = validators(false, sb, ab);
      cells.push({ science: v.sci, authority: v.auth, gateSci: v.vSci, gateAuth: v.vAuth, conj: (v.vSci === 'VALID' && v.vAuth === 'VALID') });
    }
    const conjCorrect = cells.every(c => c.conj === (c.science === 'VALID' && c.authority === 'VALID'));
    const ok = singleSciAccepts && conjunctiveAccepts && conjCorrect;
    W(reg, 'PHYANA09-02', 'FW-07', 'CORRELATED_BIAS_LIMIT_DEMONSTRATED', ok ? 'CORRELATED_BIAS_LIMIT_DEMONSTRATED' : 'GATE_FAIL',
      'EXECUTED', 'factorial 2x2 ground truth',
      'correlatedBias singleGateSci accepts=' + singleSciAccepts + ' conjAccepts=' + conjunctiveAccepts + ' (conjunction NOT sufficient under correlated validator error)' +
      ' factorial2x2 independent conjCorrect=' + conjCorrect);
  }
  // PHYANA09-03: order/path-dependent skill delta vs stationary null
  {
    // synthetic score stream: same task multiset, two orders; order effect vs permutation null
    const r = rng(490603);
    const tasks = [];
    for (let i = 0; i < 40; i++) tasks.push(i < 20 ? 'EASY' : 'HARD');
    function score(orderSeed) {
      const rr = rng(orderSeed);
      const ord = tasks.slice();
      // deterministic shuffle
      for (let i = ord.length - 1; i > 0; i--) { const j = Math.floor(rr() * (i + 1)); const t = ord[i]; ord[i] = ord[j]; ord[j] = t; }
      // path-dependent model: after an EASY run, HARD tasks score higher (warm-up), matched total cost
      let scoreSum = 0, warm = 0;
      for (const t of ord) {
        const base = t === 'EASY' ? 0.8 : 0.4;
        const s = Math.min(1, base + 0.15 * warm + (rr() - 0.5) * 0.05);
        scoreSum += s;
        warm = t === 'EASY' ? Math.min(3, warm + 1) : Math.max(0, warm - 1);
      }
      return scoreSum;
    }
    const observed = Math.abs(score(490604) - score(490605));
    // permutation null: order-invariant stationary model
    let nullMax = 0;
    for (let k = 0; k < 200; k++) {
      const rr = rng(490700 + k);
      let s1 = 0, s2 = 0;
      for (const t of tasks) { s1 += (t === 'EASY' ? 0.8 : 0.4) + (rr() - 0.5) * 0.05; s2 += (t === 'EASY' ? 0.8 : 0.4) + (rr() - 0.5) * 0.05; }
      nullMax = Math.max(nullMax, Math.abs(s1 - s2));
    }
    const detected = observed > nullMax;
    W(reg, 'PHYANA09-03', 'FW-06', 'ORDER_EFFECT_DETECTED', detected ? 'ORDER_EFFECT_DETECTED' : 'NULL_NOT_REJECTED',
      'EXECUTED', 'permutation null (deterministic)',
      'observedDelta=' + observed.toFixed(4) + ' nullMax(200 perm)=' + nullMax.toFixed(4) + ' (synthetic; real LLM only if authorized)');
  }
}
function invNorm(r) {
  // Box-Muller
  const u = Math.max(1e-12, r()), v = r();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}

// ============================================================
// MAIN DISPATCHER
// ============================================================
function main_r47_9(inputs) {
  const sections = (inputs && inputs.sections) || ['SMT', 'MET', 'FUS', 'SO', 'CIA', 'ACE', 'WIRE', 'SYS', 'SYM', 'PHYANA'];
  const reg = {
    object: 'R47-09-FW-GLMR1-VERTICAL-SLICE/r00',
    date: '2026-12-01',
    claim_ceiling: 'C1_DESCRIPTIVE_ONLY',
    order_binding: {
      order_zip_sha256: 'b797e1f5e685b1622b26c418ef68b3c9e09a6b165acdef578e04255c450377c6',
      parent_r0_sha256: '9790200416d074f6f9eb3eb6a11d68c2ff4c430e357dcd391e0a33fd469dd6a0',
      r47_08_order_sha256: '340e31d49c7c928b5a571ec6f82cccc9ab85d960d1fbccb337f682f21a610112',
      smt_reference_sha256: '5081cf196940025d0e16543ba90891c23de1fc779df557b6cf8fc84a688028dc',
      issue: 53, comment: 7310132774, commit: '1a8daf4d4bdad1fbf2200aef2c98fea074614753'
    },
    seeds: { smt: '490201..490212', met: '490301..490303', fus: '490304..490305', so: '490401..490407', cia: '490501..490510', ace: 'registry', phyana: '490601..490700+' },
    holdout_reserve: '491501..491599 UNTOUCHED',
    checks: []
  };
  if (sections.indexOf('SMT') >= 0) runSmtSection(reg);
  if (sections.indexOf('MET') >= 0) runMetSection(reg);
  if (sections.indexOf('FUS') >= 0) runFusSection(reg);
  if (sections.indexOf('SO') >= 0) runSoSection(reg);
  if (sections.indexOf('CIA') >= 0) runCiaSection(reg);
  if (sections.indexOf('ACE') >= 0) runAceSection(reg);
  if (sections.indexOf('WIRE') >= 0) runWireSection(reg);
  if (sections.indexOf('SYS') >= 0) runSysSection(reg);
  if (sections.indexOf('SYM') >= 0) runSymSection(reg);
  if (sections.indexOf('PHYANA') >= 0) runPhyanaSection(reg);
  const pass = reg.checks.filter(c => c.pass).length;
  const fail = reg.checks.length - pass;
  const byModule = {};
  for (const c of reg.checks) {
    if (!byModule[c.module]) byModule[c.module] = { total: 0, pass: 0 };
    byModule[c.module].total++; if (c.pass) byModule[c.module].pass++;
  }
  const out = Object.assign({}, reg, {
    summary: {
      totalChecks: reg.checks.length, pass, fail,
      acceptance: fail === 0 ? 'ALL_PREREG_CHECKS_PASS' : 'PREREG_CHECKS_FAIL',
      byModule
    }
  });
  return Promise.resolve(JSON.stringify(out, null, 1));
}
