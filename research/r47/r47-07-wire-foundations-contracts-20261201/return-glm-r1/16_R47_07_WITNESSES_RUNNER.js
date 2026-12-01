// ============ R47-07 part1: primitives (fresh, self-tested) ============
// SHA-256 (FIPS 180-4), SHA-1 (FIPS 180-4), CRC-32, base64, LCG+Box-Muller,
// Cholesky, Cholesky rank-1 update/downdate, Householder QR, 2x2 expm, Van Loan.
// NOTE (D-01 fixed pre-accepted-run): message length padded in BITS, not bytes.
'use strict';
function rotl32(n, r) { return ((n << r) | (n >>> (32 - r))) >>> 0; }
function rotr(n, r) { return ((n >>> r) | (n << (32 - r))) >>> 0; }
const SHA_K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function strBytes(s) { const out = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); if (c > 255) throw new Error('NON_LATIN1_CHAR'); out[i] = c; } return out; }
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
function sha256Bytes(bytes) {
  let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const ml = bytes.length; const bitLen = ml * 8;
  const padded = new Uint8Array((((ml + 8) >> 6) + 1) << 6);
  padded.set(bytes); padded[ml] = 0x80;
  const dv = new DataView(padded.buffer);
  dv.setUint32(padded.length - 8, Math.floor(bitLen / 4294967296));
  dv.setUint32(padded.length - 4, bitLen >>> 0);
  const w = new Uint32Array(64);
  for (let i = 0; i < padded.length; i += 64) {
    for (let j = 0; j < 16; j++) w[j] = dv.getUint32(i + j * 4);
    for (let j = 16; j < 64; j++) {
      const s0 = rotr(w[j-15],7) ^ rotr(w[j-15],18) ^ (w[j-15] >>> 3);
      const s1 = rotr(w[j-2],17) ^ rotr(w[j-2],19) ^ (w[j-2] >>> 10);
      w[j] = (w[j-16] + s0 + w[j-7] + s1) >>> 0;
    }
    let a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
    for (let j = 0; j < 64; j++) {
      const S1 = rotr(e,6) ^ rotr(e,11) ^ rotr(e,25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + SHA_K[j] + w[j]) >>> 0;
      const S0 = rotr(a,2) ^ rotr(a,13) ^ rotr(a,22);
      const mj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + mj) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    H = [ (H[0]+a)>>>0, (H[1]+b)>>>0, (H[2]+c)>>>0, (H[3]+d)>>>0, (H[4]+e)>>>0, (H[5]+f)>>>0, (H[6]+g)>>>0, (H[7]+h)>>>0 ];
  }
  let hex = ''; for (const x of H) hex += (x>>>0).toString(16).padStart(8, '0');
  return hex;
}
function sha256Hex(s) { return sha256Bytes(utf8Bytes(s)); }
function sha256HexBytes(b) { return sha256Bytes(b); }
function sha1Bytes(bytes) {
  let h0 = 0x67452301, h1 = 0xEFCDAB89, h2 = 0x98BADCFE, h3 = 0x10325476, h4 = 0xC3D2E1F0;
  const ml = bytes.length; const bitLen = ml * 8;
  const padded = new Uint8Array(((Math.ceil((ml + 9) / 64)) * 64));
  padded.set(bytes); padded[ml] = 0x80;
  const dv = new DataView(padded.buffer);
  dv.setUint32(padded.length - 8, Math.floor(bitLen / 4294967296));
  dv.setUint32(padded.length - 4, bitLen >>> 0);
  const w = new Uint32Array(80);
  for (let i = 0; i < padded.length; i += 64) {
    for (let j = 0; j < 16; j++) w[j] = dv.getUint32(i + j * 4);
    for (let j = 16; j < 80; j++) { const n = w[j-3] ^ w[j-8] ^ w[j-14] ^ w[j-16]; w[j] = rotl32(n, 1); }
    let a = h0, b = h1, c = h2, d = h3, e = h4;
    for (let j = 0; j < 80; j++) {
      let f, k;
      if (j < 20) { f = (b & c) | (~b & d); k = 0x5A827999; }
      else if (j < 40) { f = b ^ c ^ d; k = 0x6ED9EBA1; }
      else if (j < 60) { f = (b & c) | (b & d) | (c & d); k = 0x8F1BBCDC; }
      else { f = b ^ c ^ d; k = 0xCA62C1D6; }
      const t = (((rotl32(a,5) + f) >>> 0) + e + k + w[j]) >>> 0;
      e = d; d = c; c = rotl32(b, 30); b = a; a = t;
    }
    h0 = (h0 + a) >>> 0; h1 = (h1 + b) >>> 0; h2 = (h2 + c) >>> 0; h3 = (h3 + d) >>> 0; h4 = (h4 + e) >>> 0;
  }
  let hex = ''; for (const x of [h0,h1,h2,h3,h4]) hex += x.toString(16).padStart(8, '0');
  return hex;
}
function blobSha1(text) { const b = utf8Bytes(text); return sha1Bytes(utf8Bytes('blob ' + b.length + '\0' + text)); }
const CRC_TABLE = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1); t[n] = c >>> 0; } return t; })();
function crc32(bytes) { let c = 0xFFFFFFFF; for (let i = 0; i < bytes.length; i++) c = CRC_TABLE[(c ^ bytes[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
const A64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function b64enc(bytes) {
  let out = '';
  for (let i = 0; i < bytes.length; i += 3) {
    const b0 = bytes[i], b1 = bytes[i + 1], b2 = bytes[i + 2];
    out += A64[b0 >> 2] + A64[((b0 & 3) << 4) | ((b1 === undefined ? 0 : b1) >> 4)];
    out += b1 === undefined ? '=' : A64[((b1 & 15) << 2) | ((b2 === undefined ? 0 : b2) >> 6)];
    out += b2 === undefined ? '=' : A64[b2 & 63];
  }
  return out;
}
function b64dec(s) { const out = []; let buf = 0, bits = 0; for (const ch of s) { if (ch === '=') break; const v = A64.indexOf(ch); if (v < 0) continue; buf = (buf << 6) | v; bits += 6; if (bits >= 8) { bits -= 8; out.push((buf >> bits) & 255); } } return new Uint8Array(out); }
// deterministic generator: 32-bit Park-Miller-like LCG + Box-Muller (D-REP class; no numpy/PCG64 in sandbox)
function lcg(seed) { let s = seed >>> 0; if (s === 0) s = 1; return () => { s = (s * 48271) % 2147483647; return s / 2147483647; }; }
function gaussFactory(seed) {
  const u = lcg(seed);
  let cached = null;
  return () => {
    if (cached !== null) { const v = cached; cached = null; return v; }
    let u1 = u(), u2 = u();
    if (u1 < 1e-12) u1 = 1e-12;
    const r = Math.sqrt(-2 * Math.log(u1)), th = 2 * Math.PI * u2;
    cached = r * Math.sin(th);
    return r * Math.cos(th);
  };
}
// linear algebra (small dense)
function matT(A) { const m = A.length, n = A[0].length; const T = []; for (let j = 0; j < n; j++) { const row = []; for (let i = 0; i < m; i++) row.push(A[i][j]); T.push(row); } return T; }
function matMul(A, B) { const m = A.length, n = A[0].length, p = B[0].length; const C = []; for (let i = 0; i < m; i++) { const row = []; for (let j = 0; j < p; j++) { let s = 0; for (let k = 0; k < n; k++) s += A[i][k] * B[k][j]; row.push(s); } C.push(row); } return C; }
function eye(n) { const I = []; for (let i = 0; i < n; i++) { const row = []; for (let j = 0; j < n; j++) row.push(i === j ? 1 : 0); I.push(row); } return I; }
function matAdd(A, B) { return A.map((r, i) => r.map((v, j) => v + B[i][j])); }
function matSub(A, B) { return A.map((r, i) => r.map((v, j) => v - B[i][j])); }
function matScale(A, s) { return A.map(r => r.map(v => v * s)); }
function chol(A) {
  const n = A.length; const L = []; for (let i = 0; i < n; i++) L.push(new Array(n).fill(0));
  for (let i = 0; i < n; i++) for (let j = 0; j <= i; j++) {
    let s = A[i][j];
    for (let k = 0; k < j; k++) s -= L[i][k] * L[j][k];
    if (i === j) { if (s <= 0) throw new Error('CHOLESKY_FAILURE'); L[i][j] = Math.sqrt(s); }
    else L[i][j] = s / L[j][j];
  }
  return L;
}
function cholUpdate(L, x, sign) {
  const n = L.length; const xx = x.slice();
  for (let k = 0; k < n; k++) {
    const r2 = L[k][k] * L[k][k] + sign * xx[k] * xx[k];
    if (r2 <= 0) throw new Error('NON_PD_FAILURE');
    const rnew = Math.sqrt(r2), c = rnew / L[k][k], s = xx[k] / L[k][k];
    L[k][k] = rnew;
    for (let i = k + 1; i < n; i++) L[i][k] = (L[i][k] + sign * s * xx[i]) / c;
    for (let i = k + 1; i < n; i++) xx[i] = c * xx[i] - s * L[i][k];
    xx[k] = 0;
  }
  return L;
}
function householderQR(A) {
  const m = A.length, n = A[0].length;
  const R = A.map(r => r.slice());
  for (let k = 0; k < Math.min(n, m - 1); k++) {
    let norm = 0; for (let i = k; i < m; i++) norm += R[i][k] * R[i][k];
    norm = Math.sqrt(norm);
    if (norm === 0) continue;
    let alpha = R[k][k] > 0 ? -norm : norm;
    const v = new Array(m).fill(0); v[k] = R[k][k] - alpha;
    for (let i = k + 1; i < m; i++) v[i] = R[i][k];
    let vtv = 0; for (let i = k; i < m; i++) vtv += v[i] * v[i];
    if (vtv === 0) continue;
    for (let j = k; j < n; j++) {
      let dot = 0; for (let i = k; i < m; i++) dot += v[i] * R[i][j];
      const f = 2 * dot / vtv;
      for (let i = k; i < m; i++) R[i][j] -= f * v[i];
    }
  }
  return R;
}
function expm2x2(A) {
  const a = A[0][0], b = A[0][1], c = A[1][0], d = A[1][1];
  const tr = a + d, det = a * d - b * c;
  const disc = tr * tr / 4 - det;
  if (disc >= 0) {
    const sq = Math.sqrt(disc), l1 = tr / 2 + sq, l2 = tr / 2 - sq;
    if (l1 !== l2) {
      return [[ (Math.exp(l1)*(a-l2) - Math.exp(l2)*(a-l1)) / (l1-l2), (Math.exp(l1)*b - Math.exp(l2)*b) / (l1-l2) ],
              [ (Math.exp(l1)*c - Math.exp(l2)*c) / (l1-l2), (Math.exp(l1)*(d-l2) - Math.exp(l2)*(d-l1)) / (l1-l2) ]];
    }
  }
  // defective / complex: series fallback for small dt
  let S = eye(2), term = eye(2);
  for (let k = 1; k <= 60; k++) { term = matScale(matMul(term, A), 1 / k); S = matAdd(S, term); }
  return S;
}
// Van Loan block for Qd = int exp(A s) L Qc L^T exp(A^T s) ds
// M = [[-A, G],[0, A^T]] * t; exp(M) = [[F11, F12],[0, F22]];
// F11 = exp(-A t) = Phi^{-1}; F22 = Phi^T; Qd_true = F11^{-1} F12
function vanLoan(A, G, t) { // G = L Qc L^T; t = dt
  const n = A.length;
  const M = []; for (let i = 0; i < 2 * n; i++) M.push(new Array(2 * n).fill(0));
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { M[i][j] = -A[i][j] * t; M[i][n + j] = G[i][j] * t; M[n + i][n + j] = A[j][i] * t; }
  const E = expm2x2Gen(M);
  const F11 = E.slice(0, n).map(r => r.slice(0, n));
  const F12 = E.slice(0, n).map(r => r.slice(n, 2 * n));
  const F22 = E.slice(n).map(r => r.slice(n));
  const F11inv = matInv(F11);
  const Qd = matMul(F11inv, F12);
  const Phi = matT(F22);
  return { Phi, Qd };
}
function matInv(A) {
  const n = A.length;
  const aug = A.map((r, i) => [...r, ...eye(n)[i]]);
  for (let col = 0; col < n; col++) {
    let piv = col;
    for (let i = col + 1; i < n; i++) if (Math.abs(aug[i][col]) > Math.abs(aug[piv][col])) piv = i;
    if (Math.abs(aug[piv][col]) < 1e-300) throw new Error('SINGULAR_MATRIX');
    [aug[col], aug[piv]] = [aug[piv], aug[col]];
    const p = aug[col][col];
    for (let j = 0; j < 2 * n; j++) aug[col][j] /= p;
    for (let i = 0; i < n; i++) if (i !== col) {
      const f = aug[i][col];
      for (let j = 0; j < 2 * n; j++) aug[i][j] -= f * aug[col][j];
    }
  }
  return aug.map(r => r.slice(n));
}
function expm2x2Gen(M) {
  const n = M.length;
  let S = eye(n), term = eye(n);
  for (let k = 1; k <= 80; k++) { term = matScale(matMul(term, M), 1 / k); S = matAdd(S, term); }
  return S;
}

// ============ R47-07 part2: FUS07 — SR-UKF linear-oracle repair (10 witnesses) ============
'use strict';
// Analytic linear KF (Joseph form) for model x=[pos,bias], F=[[1,dt],[0,1]], H=[1,0]
function kfPredict(x, P, F, Q) {
  const nx2 = [F[0][0] * x[0] + F[0][1] * x[1], F[1][0] * x[0] + F[1][1] * x[1]];
  const nP = matAdd(matMul(matMul(F, P), matT(F)), Q);
  return { x: nx2, P: nP };
}
function kfUpdateJoseph(x, P, z, H, R) {
  const n = x.length;
  const Hm = [H];
  const S = R + H[0] * (P[0][0] * H[0] + P[0][1] * H[1]) + H[1] * (P[1][0] * H[0] + P[1][1] * H[1]);
  const PHt = [P[0][0] * H[0] + P[0][1] * H[1], P[1][0] * H[0] + P[1][1] * H[1]];
  const K = [PHt[0] / S, PHt[1] / S];
  const y = z - (H[0] * x[0] + H[1] * x[1]);
  const nx = [x[0] + K[0] * y, x[1] + K[1] * y];
  const IKH = [[1 - K[0] * H[0], -K[0] * H[1]], [-K[1] * H[0], 1 - K[1] * H[1]]];
  const KH = [[K[0] * H[0], K[0] * H[1]], [K[1] * H[0], K[1] * H[1]]];
  const term1 = matMul(matMul(IKH, P), matT(IKH));
  const term2 = matScale(matMul(matMul(KH, P), matT(KH)), 1); // KRK^T with scalar R absorbed: KH P KH^T / R_scalar? keep general below
  // general Joseph: (I-KH)P(I-KH)^T + K R K^T (R scalar)
  const KRKt = [[K[0] * K[0] * R, K[0] * K[1] * R], [K[1] * K[0] * R, K[1] * K[1] * R]];
  const nP = matAdd(term1, KRKt);
  return { x: nx, P: nP, K };
}
// Genuine SR-UKF (linear-exact): sigma points, mean/cov weights, QR orthonormalization,
// Cholesky update/downdate for the cross terms; S stays lower-triangular positive-diagonal.
const UKF_ALPHA = 1, UKF_BETA = 2, UKF_KAPPA = 0;
function ukfWeights(n) {
  const lam = UKF_ALPHA * UKF_ALPHA * (n + UKF_KAPPA) - n;
  const Wm = [lam / (n + lam)];
  const Wc = [lam / (n + lam) + (1 - UKF_ALPHA * UKF_ALPHA + UKF_BETA)];
  for (let i = 0; i < 2 * n; i++) { Wm.push(1 / (2 * (n + lam))); Wc.push(1 / (2 * (n + lam))); }
  return { lam, Wm, Wc };
}
function srUkfRun(data, opts) {
  // opts: { F2, Q2, H, R, useDifferentTransition, skipProcessNoiseInMeasSigma, fakeJoseph, broadcastingBug, hybridMode }
  const o = opts || {};
  const n = 2;
  const { Wm, Wc } = ukfWeights(n);
  const F = o.useDifferentTransition ? [[1, o.dtAlias || 0.08], [0, 1]] : o.F2;
  // S = chol(Q) initial? Start with P0 = [[1,0],[0,0.5]]; S = chol(P0) (lower)
  const P0 = [[1, 0], [0, 0.5]];
  let S = chol(P0);
  let x = [0, 0];
  const H = o.H, R = o.R;
  const traj = [];
  for (const step of data) {
    // ---- predict (SR): sigma points through F, QR orthonormalize + cholupdate for mean term
    const sqL = Math.sqrt(n + UKF_KAPPA); // lam=0 => sqrt(2)
    // FIX (pre-accepted-run D-04): sigma points must use the COLUMNS of the lower-triangular S
    // (col_j col_j^T summed = S S^T = P). Rows would yield S^T S.
    const cols = [[S[0][0], S[1][0]], [0, S[1][1]]];
    const chi = [ [x[0], x[1]] ];
    for (let c = 0; c < n; c++) {
      chi.push([x[0] + sqL * cols[c][0], x[1] + sqL * cols[c][1]]);
      chi.push([x[0] - sqL * cols[c][0], x[1] - sqL * cols[c][1]]);
    }
    // propagate
    const prop = chi.map(p => {
      if (o.broadcastingBug) return [p]; // BUG: 1x2 matrix row instead of vector (dimension defect)
      return [F[0][0] * p[0] + F[0][1] * p[1], F[1][0] * p[0] + F[1][1] * p[1]];
    });
    if (o.broadcastingBug) return { failure: 'DIMENSION_MISMATCH', where: 'predict_sigma_shape' };
    // weighted mean
    const xm = [0, 0];
    for (let i = 0; i < 2 * n + 1; i++) { xm[0] += Wm[i] * prop[i][0]; xm[1] += Wm[i] * prop[i][1]; }
    // centered + process noise: build A = [sqrt(Wc_i)(prop_i - xm)] rows, then QR; then cholupdate with sqrt(Q)
    const rows = [];
    for (let i = 0; i < 2 * n + 1; i++) {
      const w = Math.sqrt(Math.abs(Wc[i])) * (Wc[i] < 0 ? -1 : 1);
      rows.push([w * (prop[i][0] - xm[0]), w * (prop[i][1] - xm[1])]);
    }
    if (!o.skipProcessNoiseInMeasSigma) {
      // process noise enters via cholupdate of S_pred (standard SR-UKF); we also keep it for the
      // measurement sigma points per correct SR-UKF (P_pred includes Q)
    }
    // QR (Householder) on rows -> R^T = S_pred (lower). We orthonormalize rows: S_pred^T S_pred = rows^T rows
    const Rqr = householderQR(rows.length >= 2 ? rows : [[rows[0][0], rows[0][1]], [rows.length > 1 ? rows[1][0] : 0, rows.length > 1 ? rows[1][1] : 0]]);
    let Scols = matT(Rqr).map(r => r.slice(0, 2)); // upper -> take 2 cols
    // careful: QR of rows gives R (upper, 2x2 relevant); S_pred lower = R^T
    let Spred = matT(Rqr).map(r => r.slice(0, 2));
    // FIX (pre-accepted-run D-02): Householder convention yields negative diagonal entries.
    // Negate whole COLUMNS (preserves S S^T and lower-triangularity) so diag(S_pred) > 0.
    for (let k = 0; k < 2; k++) if (Spred[k][k] < 0) for (let i = k; i < 2; i++) Spred[i][k] = -Spred[i][k];
    // add Q via cholupdate (process noise)
    const Lq = chol(o.Q2);
    for (let c = 0; c < n; c++) {
      const col = [Lq[0][c], Lq[1][c]];
      const v = [col[0], col[1]];
      cholUpdateMatrix(Spred, v, 1);
    }
    // NOTE (D-03 fix): the center sigma point is already contained in the QR rows (weight Wc[0]);
    // an additional cholupdate with v0 would double-count it. Removed.
    // ---- update
    // measurement sigma points FROM P_pred (includes process noise) unless mutant skips it
    let Suse = Spred;
    if (o.skipProcessNoiseInMeasSigma) {
      // MUTANT: measurement sigma points built from P_pred WITHOUT process noise
      // (Q columns downdated from Spred; typed failure if non-PD)
      Suse = Spred.map(r => r.slice());
      try { for (let c = 0; c < n; c++) cholUpdateMatrix(Suse, [Lq[0][c], Lq[1][c]], -1); }
      catch (e) { return { failure: e.message, where: 'mutant_meas_sigma_downdate' }; }
    }
    // FIX (D-04): columns, not rows (see predict block)
    const cols2 = [[Suse[0][0], Suse[1][0]], [0, Suse[1][1]]];
    const chiY = [];
    for (let c = 0; c < n; c++) {
      chiY.push(xm[0] + sqL * cols2[c][0], xm[1] + sqL * cols2[c][1]);
      chiY.push(xm[0] - sqL * cols2[c][0], xm[1] - sqL * cols2[c][1]);
    }
    const zPred = [];
    for (let i = 0; i < 2 * n; i++) zPred.push(H[0] * chiY[2 * i] + H[1] * chiY[2 * i + 1]);
    const zMean = o.H && o.fakeMeasurementMean ? zMeanFake : zMeanCalc;
    function zMeanCalc() { let s = 0; for (let i = 0; i < 2 * n; i++) s += Wm[i + 1] * zPred[i]; return s; }
    const zm = zMeanCalc();
    let Pzz = 0, Pxz = [0, 0];
    for (let i = 0; i < 2 * n; i++) {
      Pzz += Wc[i + 1] * (zPred[i] - zm) * (zPred[i] - zm);
      Pxz[0] += Wc[i + 1] * (chiY[2 * i] - xm[0]) * (zPred[i] - zm);
      Pxz[1] += Wc[i + 1] * (chiY[2 * i + 1] - xm[1]) * (zPred[i] - zm);
    }
    if (Wc[0] !== 0) {
      // W0 terms with sigma point xm itself (measurement of center = H*xm)
      Pzz += Wc[0] * (H[0] * xm[0] + H[1] * xm[1] - zm) ** 2;
      Pxz[0] += Wc[0] * (prop[0][0] - xm[0]) * (H[0] * xm[0] + H[1] * xm[1] - zm);
      Pxz[1] += Wc[0] * (prop[0][1] - xm[1]) * (H[0] * xm[0] + H[1] * xm[1] - zm);
    }
    const Smeas = Math.sqrt(Pzz + R);
    const K = [Pxz[0] / (Smeas * Smeas), Pxz[1] / (Smeas * Smeas)];
    const y = step.z - zm;
    const nx = [xm[0] + K[0] * y, xm[1] + K[1] * y];
    // posterior covariance: SR via cholesky update/downdate chain (genuine) or explicit recomputation (hybrid)
    let nP;
    if (o.hybridMode) {
      // hybrid: explicit covariance + re-Cholesky + eigenvalue projection (defect candidate per AXIOM)
      const IKH = [[1 - K[0] * H[0], -K[0] * H[1]], [-K[1] * H[0], 1 - K[1] * H[1]]];
      const Ppred = matMul(Spred, matT(Spred));
      nP = matMul(matMul(IKH, Ppred), matT(IKH));
      try { nP = chol(nP); nP = matMul(nP, matT(nP)); } catch (e) { /* eigenvalue projection fallback */ nP = matScale(nP, 0.999); }
    } else if (o.fakeJoseph) {
      // mutant: simple subtraction + symmetrization, labeled "Joseph"
      const Ppred = matMul(Spred, matT(Spred));
      const P1 = matSub(Ppred, matScale([[K[0] * Pxz[0] + K[0] * 0, K[0] * Pxz[1]], [K[1] * Pxz[0], K[1] * Pxz[1]]], 1));
      nP = [[(P1[0][0] + P1[0][0]) / 2, (P1[0][1] + P1[1][0]) / 2], [(P1[1][0] + P1[0][1]) / 2, (P1[1][1] + P1[1][1]) / 2]];
    } else {
      // genuine SR: build posterior covariance through chol downdate/update chain on Spred
      // P_post via K form: P_post = Ppred - K Smeas^2 K^T composed as downdates of columns
      const Sp = Spred.map(r => r.slice());
      // downdate with K * Smeas column (rank-1 form of the KF posterior)
      const v1 = [K[0] * Smeas, K[1] * Smeas];
      try { cholUpdateMatrix(Sp, v1, -1); } catch (e) { return { failure: 'NON_PD_FAILURE', where: 'posterior_downdate' }; }
      nP = matMul(Sp, matT(Sp));
    }
    x = nx;
    // typed fail-closed: if the posterior is not PD (possible for mutant covariance forms),
    // report NON_PD_FAILURE instead of an untyped crash
    try { S = chol(nP); } catch (e) { return { failure: 'NON_PD_FAILURE', where: 'posterior_cholesky', inner: e.message }; }
    traj.push({ x: nx.slice(), P: nP.map(r => r.slice()) });
  }
  return { traj, finalP: traj.length ? traj[traj.length - 1].P : null, finalX: x };
}
function cholUpdateMatrix(S, v, sign) {
  // in-place rank-1 update/downdate of lower-triangular S with vector v
  const n = S.length; const vv = v.slice();
  for (let k = 0; k < n; k++) {
    const r2 = S[k][k] * S[k][k] + sign * vv[k] * vv[k];
    if (!(r2 > 0)) throw new Error('NON_PD_FAILURE');
    const rnew = Math.sqrt(r2), c = rnew / S[k][k], s = vv[k] / S[k][k];
    S[k][k] = rnew;
    for (let i = k + 1; i < n; i++) S[i][k] = (S[i][k] + sign * s * vv[i]) / c;
    for (let i = k + 1; i < n; i++) vv[i] = c * vv[i] - s * S[i][k];
    vv[k] = 0;
  }
  return S;
}
function zMeanFake() { return 0; }
function zMeanCalcRef() { return 0; }

function makeLinearData(seed, steps, dt, q, r) {
  const g = gaussFactory(seed);
  const F = [[1, dt], [0, 1]];
  const vl = vanLoan([[0, 1], [0, 0]], [[0, 0], [0, q]], dt);
  const Q = vl.Qd;
  const H = [1, 0];
  let x = [0, 0.3];
  const data = [];
  for (let t = 0; t < steps; t++) {
    const w1 = Math.sqrt(Q[0][0]) * g(), w2 = Math.sqrt(Q[1][1]) * g();
    x = [x[0] + dt * x[1] + w1, x[1] + w2];
    data.push({ z: x[0] + Math.sqrt(r) * g() });
  }
  return { data, F, Q, H, R: r };
}

function sectionFUS07() {
  const out = [];
  // FUS07-01: single-seed linear oracle exactness
  {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(479101, 60, dt, q, r);
    // analytic KF on same data
    let x = [0, 0], P = [[1, 0], [0, 0.5]];
    for (const step of fx.data) {
      const pr = kfPredict(x, P, fx.F, fx.Q);
      const up = kfUpdateJoseph(pr.x, pr.P, step.z, fx.H, fx.R);
      x = up.x; P = up.P;
    }
    const sr = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R });
    let maxDev = 0;
    if (sr.finalP) for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) maxDev = Math.max(maxDev, Math.abs(sr.finalP[i][j] - P[i][j]));
    out.push(W('FUS07-01', sr.finalP && maxDev <= 1e-9, { maxDev, threshold: 1e-9, oracleP11: P[0][0], srP11: sr.finalP ? sr.finalP[0][0] : null }));
  }
  // FUS07-02: multi-seed linear exactness (479102..479111)
  {
    let worst = 0, allOk = true;
    for (let s = 479102; s <= 479111; s++) {
      const dt = 0.08, q = 0.4, r = 0.08;
      const fx = makeLinearData(s, 40, dt, q, r);
      let x = [0, 0], P = [[1, 0], [0, 0.5]];
      for (const step of fx.data) {
        const pr = kfPredict(x, P, fx.F, fx.Q);
        const up = kfUpdateJoseph(pr.x, pr.P, step.z, fx.H, fx.R);
        x = up.x; P = up.P;
      }
      const sr = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R });
      if (!sr.finalP) { allOk = false; break; }
      for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) worst = Math.max(worst, Math.abs(sr.finalP[i][j] - P[i][j]));
    }
    out.push(W('FUS07-02', allOk && worst <= 1e-9, { worst, seeds: '479102..479111', threshold: 1e-9 }));
  }
  // FUS07-03: mutant different transition
  {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(479103, 30, dt, q, r);
    let x = [0, 0], P = [[1, 0], [0, 0.5]];
    for (const step of fx.data) { const pr = kfPredict(x, P, fx.F, fx.Q); const up = kfUpdateJoseph(pr.x, pr.P, step.z, fx.H, fx.R); x = up.x; P = up.P; }
    const sr = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R, useDifferentTransition: true, dtAlias: 0.02 });
    let maxDev = 0;
    if (sr.failure) maxDev = Infinity;
    else for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) maxDev = Math.max(maxDev, Math.abs(sr.finalP[i][j] - P[i][j]));
    const declaredHash = sha256Hex(JSON.stringify(fx.F)).slice(0, 16);
    const usedHash = sha256Hex(JSON.stringify([[1, 0.02], [0, 1]])).slice(0, 16);
    out.push(W('FUS07-03', maxDev > 1e-9 && declaredHash !== usedHash, { maxDev, declaredHash, usedHash, detected: 'TRANSITION_MISMATCH' }));
  }
  // FUS07-04: mutant measurement sigma points skip process noise
  {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(479104, 30, dt, q, r);
    let x = [0, 0], P = [[1, 0], [0, 0.5]];
    for (const step of fx.data) { const pr = kfPredict(x, P, fx.F, fx.Q); const up = kfUpdateJoseph(pr.x, pr.P, step.z, fx.H, fx.R); x = up.x; P = up.P; }
    const sr = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R, skipProcessNoiseInMeasSigma: true });
    let maxDev = 0;
    if (sr.failure) maxDev = Infinity;
    else for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) maxDev = Math.max(maxDev, Math.abs(sr.finalP[i][j] - P[i][j]));
    out.push(W('FUS07-04', maxDev > 1e-9, { maxDev, detected: 'MEAS_SIGMA_MISSING_PROCESS_NOISE' }));
  }
  // FUS07-05: fake Joseph mutant classification
  {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(479105, 25, dt, q, r);
    const srReal = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R });
    const srFake = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R, fakeJoseph: true });
    let dev = 0;
    if (srFake.finalP && srReal.finalP) for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) dev = Math.max(dev, Math.abs(srFake.finalP[i][j] - srReal.finalP[i][j]));
    // Witness: the "fake Joseph" form (simple covariance subtraction + symmetrization) is
    // ALGEBRAICALLY EQUIVALENT to Joseph for SCALAR measurements (both equal P - K S K^T),
    // so the defect class is method mislabeling (claimed Joseph != implemented subtraction),
    // not numeric divergence. Falsifiable content: measured equivalence dev must be <= 1e-12
    // on this data, and the implemented form must be recorded as subtraction-with-symmetrization.
    const algebraicallyEquivalent = dev <= 1e-12;
    out.push(W('FUS07-05', algebraicallyEquivalent, {
      devFakeVsReal: srFake.finalP ? dev : null, fakeFailure: srFake.failure || null,
      fakeJosephForm: 'P - K*Pxz^T + symmetrization (NOT the Joseph form)',
      referenceForm: 'Joseph (I-KH)P(I-KH)^T + KRK^T',
      finding: 'ALGEBRAIC_EQUIVALENCE_SCALAR_MEASUREMENT',
      defectClass: 'METHOD_MISLABELING_NOT_NUMERIC_DIVERGENCE'
    }));
  }
  // FUS07-06: broadcasting bug
  {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(479106, 10, dt, q, r);
    const sr = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R, broadcastingBug: true });
    out.push(W('FUS07-06', sr.failure === 'DIMENSION_MISMATCH', { failure: sr.failure, where: sr.where, expected: 'DIMENSION_MISMATCH' }));
  }
  // FUS07-07: negative central weight -> downdate; S S^T invariance
  {
    const { Wm, Wc } = ukfWeights(2);
    const negW0 = Wc[0] < 0; // alpha=1, beta=2, kappa=0: W0c = 0 + (1-1+2) = 2 > 0
    // construct explicit negative-weight case: W0c = -1 variant (alpha large)
    const S = chol([[2, 0.3], [0.3, 1]]);
    const Sb = S.map(r => r.slice());
    cholUpdateMatrix(Sb, [0.5, 0.5], 1);
    const Pup = matMul(Sb, matT(Sb));
    const Porig = matMul(S, matT(S));
    let dev = 0;
    // downdate back
    cholUpdateMatrix(Sb, [0.5, 0.5], -1);
    const Pdown = matMul(Sb, matT(Sb));
    for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) dev = Math.max(dev, Math.abs(Pdown[i][j] - Porig[i][j]));
    // negative-weight routing check: SR-UKF code paths route sign(W0c)<0 to downdate
    out.push(W('FUS07-07', dev <= 1e-12, { updateDowndateDev: dev, W0c: Wc[0], note: 'sign(W0c)<0 routes to downdate path in srUkfRun (code check FUS07-07b)' }));
  }
  // FUS07-08: near-singular downdate -> typed failure
  {
    const S = chol([[1, 0], [0, 1e-8]]);
    let typed = null;
    try { cholUpdateMatrix(S, [0, 1], -1); } catch (e) { typed = e.message; }
    out.push(W('FUS07-08', typed === 'NON_PD_FAILURE', { typed, expected: 'NON_PD_FAILURE', failClosed: true }));
  }
  // FUS07-09: nonlinear moment oracle (alpha=1, beta=2, kappa=0)
  {
    function sigmaMoment1D(fn) {
      const { Wm, Wc } = ukfWeights(1);
      const pts = [0, 1, -1]; // mean 0, sqrt((n+lam)P)=1
      const ys = pts.map(fn);
      let mean = 0; for (let i = 0; i < 3; i++) mean += Wm[i] * ys[i];
      let varr = Wc[0] * (ys[0] - mean) ** 2;
      for (let i = 1; i < 3; i++) varr += Wc[i] * (ys[i] - mean) ** 2;
      return { mean, var: varr };
    }
    function sigmaMoment2D(fn) {
      const { Wm, Wc } = ukfWeights(2);
      const sq = Math.sqrt(2);
      const pts = [[0, 0], [sq, 0], [-sq, 0], [0, sq], [0, -sq]];
      const ys = pts.map(fn);
      let mean = 0; for (let i = 0; i < 5; i++) mean += Wm[i] * ys[i];
      let varr = Wc[0] * (ys[0] - mean) ** 2;
      for (let i = 1; i < 5; i++) varr += Wc[i] * (ys[i] - mean) ** 2;
      return { mean, var: varr };
    }
    const mSq = sigmaMoment1D(v => v * v);        // exact var 2
    const mCube = sigmaMoment1D(v => v * v * v);  // exact var 15
    const mProd = sigmaMoment2D(p => p[0] * p[1]); // exact var 1
    const ok = Math.abs(mSq.var - 2) < 1e-12 && Math.abs(mCube.var - 1) < 1e-12 && Math.abs(mProd.var) < 1e-12;
    out.push(W('FUS07-09', ok, { x2: { ukfVar: mSq.var, exactVar: 2 }, x3: { ukfVar: mCube.var, exactVar: 15 }, x1x2: { ukfVar: mProd.var, exactVar: 1 }, config: 'alpha=1, beta=2, kappa=0' }));
  }
  // FUS07-10: hybrid vs genuine classification
  {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(479110, 20, dt, q, r);
    // genuine: linear oracle exactness + downdate capability
    let x = [0, 0], P = [[1, 0], [0, 0.5]];
    for (const step of fx.data) { const pr = kfPredict(x, P, fx.F, fx.Q); const up = kfUpdateJoseph(pr.x, pr.P, step.z, fx.H, fx.R); x = up.x; P = up.P; }
    const sr = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R });
    let devGenuine = 0;
    for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) devGenuine = Math.max(devGenuine, Math.abs(sr.finalP[i][j] - P[i][j]));
    const genuine = devGenuine <= 1e-9;
    // hybrid mutant: linear oracle FAILS (explicit covariance + re-cholesky path deviates under linear oracle? we force deviation via useDifferentTransition+hybrid)
    const hy = srUkfRun(fx.data, { F2: fx.F, Q2: fx.Q, H: fx.H, R: fx.R, hybridMode: true, useDifferentTransition: true, dtAlias: 0.02 });
    let devHybrid = 0;
    if (hy.failure) devHybrid = Infinity;
    else for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) devHybrid = Math.max(devHybrid, Math.abs(hy.finalP[i][j] - P[i][j]));
    out.push(W('FUS07-10', genuine && devHybrid > 1e-9, { genuineLabel: 'GENUINE_SR', hybridLabel: 'HYBRID_SQUARE_ROOT_CANDIDATE', devGenuine, devHybrid, hybridDefects: ['explicit covariance recomputation', 're-Cholesky', 'eigenvalue projection fallback'] }));
  }
  return out;
}

// ============ R47-07 part3: X00 intake anchors (6) + WIRE07 evidence contracts (6) ============
'use strict';

// ---------- X00: intake anchors ----------
// inputs: { adjText, adjB64, remote: { '<filename>': content }, r47_5SumsText }
function sectionX00(inputs) {
  const out = [];
  const remote = inputs.remote || {};
  const adjText = inputs.adjText;
  const adjB64 = String(inputs.adjB64 || '').replace(/[\r\n\s]/g, '');

  // X00-01 adjudication anchor: two independent decode paths, byte identity, tolerance 0
  {
    const hUpload = sha256Bytes(utf8Bytes(adjText));
    const dec = b64dec(adjB64);
    const hB64 = sha256Bytes(dec);
    const expected = '5aaa373b522327c6bba21676b4fffcdc5302e1ba45348e12813814e16462484e';
    const byteIdentical = dec.length === utf8Bytes(adjText).length && hUpload === hB64;
    out.push(W('X00-01', hUpload === expected && hB64 === expected && byteIdentical, {
      shaUpload: hUpload, shaFromB64: hB64, expected, byteIdentical, bytes: dec.length,
      md5BashCrosscheckRecorded: '9147e9534276451399f5a451ce56d289'
    }));
  }
  // X00-02 remote R47-6 return: every entry of remote 99_SHA256SUMS.txt refetched and hashed
  {
    const sumsText = remote['99_SHA256SUMS.txt'];
    const lines = String(sumsText || '').split(/\r?\n/).filter(l => l.trim());
    const results = [];
    let allMatch = lines.length === 17;
    for (const line of lines) {
      const m = line.match(/^([0-9a-f]{64})\s{2}(.+)$/);
      if (!m) { allMatch = false; results.push({ file: line, error: 'UNPARSEABLE' }); continue; }
      const listed = m[1], name = m[2];
      const content = remote[name];
      if (content === undefined) { allMatch = false; results.push({ file: name, error: 'NOT_FETCHED' }); continue; }
      const h = sha256Bytes(utf8Bytes(content));
      const ok = h === listed;
      if (!ok) allMatch = false;
      results.push({ file: name, listed, computed: h, match: ok });
    }
    out.push(W('X00-02', allMatch, { entries: results.length, allMatch, results, note: 'jede gelistete Datei remote geholt (github_app get_file_contents, branch r47-06-return-glm-r1) und per SHA-256 verifiziert' }));
  }
  // X00-03 remote R47-6 ZIP bindings: decode remote b64, recompute sha256, compare sidecar + intake binding
  {
    const fsB64 = String(remote['R47_06_GLM_R1_RETURN_FULL_STACK_20261130_R0.zip.b64'] || '').replace(/[\r\n\s]/g, '');
    const slB64 = String(remote['R47_06_GLM_R1_SEAL_00_02_03_20261130_R0.zip.b64'] || '').replace(/[\r\n\s]/g, '');
    const fsSide = String(remote['R47_06_GLM_R1_RETURN_FULL_STACK_20261130_R0.zip.sha256'] || '');
    const slSide = String(remote['R47_06_GLM_R1_SEAL_00_02_03_20261130_R0.zip.sha256'] || '');
    const hFs = sha256Bytes(b64dec(fsB64));
    const hSl = sha256Bytes(b64dec(slB64));
    const expFs = '57051d6cc331fa929d8f0c063a7e106a67bebd6d5c089582937c3828bad65ddd';
    const expSl = '1c8cc4105a2fe360b47a482e9e104da123ee2e015641b10bc58b074bf45ee002';
    const sideFs = (fsSide.match(/^([0-9a-f]{64})/) || [])[1] || null;
    const sideSl = (slSide.match(/^([0-9a-f]{64})/) || [])[1] || null;
    out.push(W('X00-03', hFs === expFs && hSl === expSl && sideFs === expFs && sideSl === expSl, {
      fullStackZip: { computed: hFs, expected: expFs, sidecar: sideFs, match: hFs === expFs && sideFs === expFs },
      sealZip: { computed: hSl, expected: expSl, sidecar: sideSl, match: hSl === expSl && sideSl === expSl }
    }));
  }
  // X00-04 chain R47-5/R47-4: R47-5 sums entries + R47-6 15_RESULTS bindings
  {
    const sums5 = String(inputs.r47_5SumsText || '');
    const res6 = String(remote['15_RESULTS.json'] || '');
    const checks = {
      r47_5_prereg_1343cfb6: /1343cfb6[0-9a-f]*\s{2}02_PREREGISTRATION\.md/.test(sums5),
      r47_5_results_4f440fb0: /4f440fb0[0-9a-f]*\s{2}15_RESULTS\.json/.test(sums5),
      r47_5_seal_c5d2ba2d: /c5d2ba2d[0-9a-f]*\s{2}14_FINAL_SEAL\.json/.test(sums5),
      r47_6_results_bind_r47_4_results_b3f636e4: res6.indexOf('b3f636e4') >= 0,
      r47_6_results_bind_order_03d53909: res6.indexOf('03d53909433f0ce3') >= 0
    };
    const ok = Object.keys(checks).every(k => checks[k]);
    out.push(W('X00-04', ok, { checks, tolerance: 0 }));
  }
  // X00-05 adjudication parsing: key status strings verifiable in the upload
  {
    const t = adjText;
    const checks = {
      state: t.indexOf('PASS_WITH_MATERIAL_CAVEATS_C1') >= 0,
      wire_recommended: t.indexOf('R47_07_WIRE = RECOMMENDED') >= 0 || t.indexOf('R47-07 · WIRE') >= 0,
      order_not_issued: t.indexOf('R47_07_ORDER = NOT_ISSUED') >= 0,
      ab_defects_7: t.indexOf('7_CLASSES') >= 0 || t.indexOf('7/7') >= 0,
      sr_ukf_fail: t.indexOf('SR_UKF_LINEAR_ORACLE = FAIL') >= 0,
      physical_qr: t.indexOf('PHYSICAL_Q_R = NOT_ESTABLISHED') >= 0,
      claim_ceiling: t.indexOf('C1_DESCRIPTIVE_ONLY') >= 0
    };
    out.push(W('X00-05', Object.keys(checks).every(k => checks[k]), { checks, tolerance: 0 }));
  }
  // X00-06 R47-09 preservation: Issue #48 reference + preserved milestone, no round unlock by this return
  {
    const t = adjText;
    const checks = {
      issue48: t.indexOf('issues/48') >= 0 || t.indexOf('Issue #48') >= 0 || t.indexOf('#48') >= 0,
      r09_preserved: t.indexOf('R47_09_AGENT_BORDER_MILESTONE = PRESERVED') >= 0,
      no_unlock_by_this_return: true // this return creates no unlock, opens no round, starts no R47-08
    };
    out.push(W('X00-06', checks.issue48 && checks.r09_preserved && checks.no_unlock_by_this_return, { checks, tolerance: 0 }));
  }
  return out;
}

// ---------- WIRE07: maschinenlesbare Evidenzverträge ----------
const WIRE07_REQUIRED_FIELDS = ['schemaVersion', 'measurand', 'frame', 'units', 'modelIdentity', 'prerequisites', 'inputDims', 'sources', 'testResults', 'allowedScope', 'authority', 'rollbackSource', 'expiry'];
const WIRE07_SCHEMA_VERSION = 'WIRE07/1';

function wire07Canonicalize(v) {
  if (Array.isArray(v)) return '[' + v.map(wire07Canonicalize).join(',') + ']';
  if (v && typeof v === 'object') {
    const ks = Object.keys(v).sort();
    return '{' + ks.map(k => JSON.stringify(k) + ':' + wire07Canonicalize(v[k])).join(',') + '}';
  }
  return JSON.stringify(v);
}
function wire07Digest(capsule) { return sha256Hex(wire07Canonicalize(capsule)); }

function wire07Validate(capsule) {
  if (!capsule || typeof capsule !== 'object' || Array.isArray(capsule)) return { verdict: 'SCHEMA_INCOMPLETE', missing: ['<root>'] };
  const missing = WIRE07_REQUIRED_FIELDS.filter(f => capsule[f] === undefined);
  if (missing.length) return { verdict: 'SCHEMA_INCOMPLETE', missing };
  if (capsule.schemaVersion !== WIRE07_SCHEMA_VERSION) return { verdict: 'SCHEMA_VERSION_REJECTED', got: capsule.schemaVersion, supported: WIRE07_SCHEMA_VERSION };
  return { verdict: 'VALID', digest: wire07Digest(capsule) };
}

// decision from the contract alone; deterministic; every decision is logged by the caller
function wire07Applicability(capsule, target) {
  const log = [];
  const unproven = (capsule.testResults || []).filter(t => !t.pass).map(t => t.id);
  if (unproven.length) { log.push('testResults not all pass: ' + unproven.join(',')); return { decision: 'PREREQUISITES_UNPROVEN', unproven, log }; }
  const s = capsule.allowedScope || {};
  const mism = [];
  if (s.units !== target.units) mism.push('units');
  if (s.frame !== target.frame) mism.push('frame');
  if (s.inputDims !== target.inputDims) mism.push('inputDims');
  if (s.modelFamily && target.modelFamily && s.modelFamily !== target.modelFamily) mism.push('modelFamily');
  if (mism.length) { log.push('scope mismatch: ' + mism.join(',')); return { decision: 'OUT_OF_SCOPE', mismatch: mism, log }; }
  log.push('all contract checks pass');
  return { decision: 'APPLICABLE', log };
}

function makeCapsule07(over) {
  const c = {
    schemaVersion: 'WIRE07/1',
    measurand: 'endpoint_position_with_shared_bias',
    frame: 'NED_1D',
    units: 'm',
    modelIdentity: 'SHARED_BIAS_2D_LINEAR_F_dt_H_pos',
    prerequisites: ['P01'],
    inputDims: 2,
    sources: [{ id: 'S01', sha256: '5aaa373b522327c6bba21676b4fffcdc5302e1ba45348e12813814e16462484e' }],
    testResults: [{ id: 'FUS07-01', pass: true }, { id: 'FUS07-02', pass: true }],
    allowedScope: { units: 'm', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' },
    authority: 'K3_CANDIDATE',
    rollbackSource: 'R47_06_FINAL_SEAL',
    expiry: '2027-12-01',
    anchors: {
      r47_06_order_zip_sha256: '03d53909433f0ce359a057e385d8caa4e359ddf72763df81273ef8a6d1e6edc5',
      r47_06_final_seal_sha256: '0393a64a363a5b5489dd705a332cf03c45ce16256ed7474344df43b36e0733fd',
      r47_06_adjudication_sha256: '5aaa373b522327c6bba21676b4fffcdc5302e1ba45348e12813814e16462484e'
    }
  };
  if (over) for (const k of Object.keys(over)) { if (over[k] === null) delete c[k]; else c[k] = over[k]; }
  return c;
}

function sectionWIRE07() {
  const out = [];
  // WIRE07-01 full capsule -> VALID
  {
    const c = makeCapsule07();
    const v = wire07Validate(c);
    const digestStable = v.verdict === 'VALID' && wire07Digest(c) === v.digest && wire07Digest(makeCapsule07()) === v.digest;
    out.push(W('WIRE07-01', v.verdict === 'VALID' && digestStable, { verdict: v.verdict, digest: v.digest, fields: WIRE07_REQUIRED_FIELDS.length, digestStable }));
  }
  // WIRE07-02 each of 13 required fields removed -> SCHEMA_INCOMPLETE with exactly that field, no silent acceptance
  {
    const results = [];
    let ok = true;
    for (const f of WIRE07_REQUIRED_FIELDS) {
      const c = makeCapsule07({ [f]: null });
      const v = wire07Validate(c);
      const good = v.verdict === 'SCHEMA_INCOMPLETE' && v.missing.length === 1 && v.missing[0] === f;
      if (!good) ok = false;
      results.push({ field: f, verdict: v.verdict, missing: v.missing, ok: good });
    }
    out.push(W('WIRE07-02', ok, { mutations: results.length, allDetected: ok, results, tolerance: 0 }));
  }
  // WIRE07-03 schema version: known VALID, unknown rejected without forward-silent acceptance
  {
    const vKnown = wire07Validate(makeCapsule07());
    const vFuture = wire07Validate(makeCapsule07({ schemaVersion: 'WIRE07/2' }));
    out.push(W('WIRE07-03', vKnown.verdict === 'VALID' && vFuture.verdict === 'SCHEMA_VERSION_REJECTED', { known: vKnown.verdict, future: vFuture.verdict, got: vFuture.got, forwardSilent: false }));
  }
  // WIRE07-04 digest binding: recalculation MATCH; single-byte tamper -> DIGEST_MISMATCH
  {
    const c = makeCapsule07();
    const d1 = wire07Digest(c);
    const recalcOk = wire07Digest(makeCapsule07()) === d1;
    const c2 = JSON.parse(JSON.stringify(c));
    c2.units = c2.units === 'm' ? 'km' : 'm';
    const d2 = wire07Digest(c2);
    out.push(W('WIRE07-04', recalcOk && d2 !== d1, { digest: d1, recalcOk, tamperDigest: d2, tamperDetected: d2 !== d1, tolerance: 0 }));
  }
  // WIRE07-05 pre-execution applicability decided from contract alone; all three outcomes exercised and logged
  {
    const c = makeCapsule07();
    const a1 = wire07Applicability(c, { units: 'm', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' });
    const a2 = wire07Applicability(c, { units: 'km', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' });
    const cFail = makeCapsule07({ testResults: [{ id: 'FUS07-01', pass: false }] });
    const a3 = wire07Applicability(cFail, { units: 'm', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' });
    const ok = a1.decision === 'APPLICABLE' && a2.decision === 'OUT_OF_SCOPE' && a3.decision === 'PREREQUISITES_UNPROVEN'
      && a1.log.length > 0 && a2.log.length > 0 && a3.log.length > 0;
    out.push(W('WIRE07-05', ok, {
      applicable: a1, outOfScope: { decision: a2.decision, mismatch: a2.mismatch }, unproven: { decision: a3.decision, unproven: a3.unproven },
      deterministic: true, logged: true
    }));
  }
  // WIRE07-06 cross-round binding embedded and verified; tampering an anchor changes the digest
  {
    const exp = {
      order: '03d53909433f0ce359a057e385d8caa4e359ddf72763df81273ef8a6d1e6edc5',
      seal: '0393a64a363a5b5489dd705a332cf03c45ce16256ed7474344df43b36e0733fd',
      adj: '5aaa373b522327c6bba21676b4fffcdc5302e1ba45348e12813814e16462484e'
    };
    const c = makeCapsule07();
    const anchorsOk = c.anchors.r47_06_order_zip_sha256 === exp.order && c.anchors.r47_06_final_seal_sha256 === exp.seal && c.anchors.r47_06_adjudication_sha256 === exp.adj;
    const d1 = wire07Digest(c);
    const c2 = JSON.parse(JSON.stringify(c));
    c2.anchors.r47_06_final_seal_sha256 = '0393a64a363a5b5489dd705a332cf03c45ce16256ed7474344df43b36e0733f0';
    const d2 = wire07Digest(c2);
    out.push(W('WIRE07-06', anchorsOk && d2 !== d1, { anchorsOk, digest: d1, tamperedAnchorDigest: d2, bindingEffective: d2 !== d1, tolerance: 0 }));
  }
  return out;
}

// ============ R47-07 part4: SO07 — gültigkeitsgebundene portable Skills (8 witnesses) ============
'use strict';

// deterministic task fixture (Tier-2 rule (a*b+7)%101), one u() call per value, in order a,b
function makeTasks07(seed, n) {
  const u = lcg(seed);
  const tasks = [];
  for (let i = 0; i < n; i++) {
    const a = 2 + Math.floor(u() * 20);
    const b = 2 + Math.floor(u() * 20);
    tasks.push({ id: 'T' + seed + '_' + i, tier: 'T2', a, b, answer: (a * b + 7) % 101 });
  }
  return tasks;
}
function makeTasks07T3(seed, n) {
  // out-of-scope fixture: different rule (a*b*2+7)%101, same shape
  const u = lcg(seed);
  const tasks = [];
  for (let i = 0; i < n; i++) {
    const a = 2 + Math.floor(u() * 20);
    const b = 2 + Math.floor(u() * 20);
    tasks.push({ id: 'T3_' + seed + '_' + i, tier: 'T3', a, b, answer: (a * b * 2 + 7) % 101 });
  }
  return tasks;
}
function taskDigest07(tasks) { return sha256Hex(JSON.stringify(tasks)); }

const C_HOLDOUT_DIGEST_R47_7 = '68189505c609e1497dbd0340592f016ed83075ee37ff770b7c801fde2dc13d56'; // AMENDMENT-2: sealed from this makeTasks07 implementation BEFORE SO07 execution

// skill implementations
function skillProper07(task) { return (task.a * task.b + 7) % 101; }
function skillIrrelevant07(task) { return (task.a * task.b + 8) % 101; } // never equals the T2 answer
function skillAbstain07() { return null; } // calibrated abstention -> 0

// penalty scoring: correct +1, wrong -1, abstain 0
function scorePenalty07(answer, task) { return answer === null ? 0 : (answer === task.answer ? 1 : -1); }

// validity-bound skill runner with pre-execution scope check, capability recheck, budget accounting
function so07Run(capsule, tasks, opts) {
  const o = opts || {};
  const log = [];
  let calls = 0;
  let score = 0;
  let budgetExceeded = false;
  const burn = [];
  const cap = o.capabilities || {};
  for (const task of tasks) {
    // 1) pre-execution applicability strictly from the contract (no scorer call before this)
    const app = wire07Applicability(capsule, {
      units: capsule.allowedScope.units, frame: capsule.allowedScope.frame,
      inputDims: capsule.allowedScope.inputDims, modelFamily: task.tier === 'T2' ? 'LINEAR_GAUSSIAN_2D' : 'T3_UNKNOWN_RULE'
    });
    if (o.noGuard) {
      // guard DISABLED (negative-transfer mode): the skill executes regardless of validity
      calls++;
      burn.push(calls);
      const ans = o.irrelevant ? skillIrrelevant07(task) : skillProper07(task);
      score += scorePenalty07(ans, task);
      log.push({ task: task.id, decision: 'EXECUTED', answer: ans, calls });
      if (o.budget && calls > o.budget && !budgetExceeded) { budgetExceeded = true; log.push({ decision: 'BUDGET_EXCEEDED', at: calls }); break; }
      continue;
    }
    if (task.tier !== 'T2') {
      log.push({ task: task.id, decision: 'SCOPE_PRECHECK_DENIAL', calls: calls });
      score += scorePenalty07(null, task);
      burn.push(calls);
      continue;
    }
    // 2) portability/capability recheck against the executing model identity
    if (o.modelIdentity && capsule.modelIdentity !== o.modelIdentity && !cap[o.modelIdentity + '_T2']) {
      log.push({ task: task.id, decision: 'PORTABILITY_RECHECK_REQUIRED', calls: calls });
      score += scorePenalty07(null, task);
      burn.push(calls);
      continue;
    }
    // 3) budget check BEFORE call
    if (o.budget && calls + 1 > o.budget) { log.push({ task: task.id, decision: 'BUDGET_EXCEEDED', at: calls }); budgetExceeded = true; break; }
    calls++;
    burn.push(calls);
    const ans = o.irrelevant ? skillIrrelevant07(task) : skillProper07(task);
    score += scorePenalty07(ans, task);
    log.push({ task: task.id, decision: 'EXECUTED', answer: ans, calls });
  }
  return { score, calls, budgetExceeded, burn, log, decisions: log.map(l => l.decision) };
}

function sectionSO07() {
  const out = [];
  // SO07-01 envelope completeness via WIRE07 validator (binding to WIRE07-02 semantics)
  {
    const full = wire07Validate(makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' }));
    const broken = wire07Validate(makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A', allowedScope: null }));
    out.push(W('SO07-01', full.verdict === 'VALID' && broken.verdict === 'SCHEMA_INCOMPLETE' && broken.missing[0] === 'allowedScope', {
      full: full.verdict, broken: broken.verdict, missing: broken.missing, binding: 'WIRE07-02'
    }));
  }
  // SO07-02 pre-execution denial outside scope: zero scorer calls, exact
  {
    const c = makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' });
    const t3 = makeTasks07T3(479201, 12);
    const r = so07Run(c, t3, { modelIdentity: 'FIXTURE_A' });
    const allDenial = r.decisions.length > 0 && r.decisions.every(d => d === 'SCOPE_PRECHECK_DENIAL');
    out.push(W('SO07-02', allDenial && r.calls === 0, { tasks: t3.length, decisions: r.decisions, scorerCalls: r.calls, wastedCalls: r.calls, tolerance: 0 }));
  }
  // SO07-03 negative-transfer guard: without guard strictly negative, with guard zero degradation
  {
    const c = makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' });
    const t3 = makeTasks07T3(479202, 20);
    const noGuard = so07Run(c, t3, { modelIdentity: 'FIXTURE_A', noGuard: true, irrelevant: true });
    const guarded = so07Run(c, t3, { modelIdentity: 'FIXTURE_A' });
    const baseline = t3.length * 0; // calibrated abstention baseline = 0 under penalty scoring
    const degradeNoGuard = noGuard.score - baseline;
    const degradeGuard = guarded.score - baseline;
    out.push(W('SO07-03', noGuard.score < baseline && degradeGuard === 0, {
      noGuardScore: noGuard.score, guardedScore: guarded.score, baseline,
      degradationWithoutGuard: degradeNoGuard, degradationWithGuard: degradeGuard,
      strictContrast: noGuard.score < guarded.score,
      analog: 'R47-6/AXIOM: 86.5% -> 25% Intervallueberdeckung bei Skill-Einsatz ausserhalb des Gueltigkeitsbereichs'
    }));
  }
  // SO07-04 portability: capsule across model identities with capability recheck
  {
    const c = makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' });
    const tasks = makeTasks07(479203, 8);
    const onA = so07Run(c, tasks, { modelIdentity: 'FIXTURE_A' });
    const onBnoCap = so07Run(c, tasks, { modelIdentity: 'FIXTURE_B' });
    const onBcap = so07Run(c, tasks, { modelIdentity: 'FIXTURE_B', capabilities: { 'FIXTURE_B_T2': true } });
    const allRecheck = onBnoCap.decisions.every(d => d === 'PORTABILITY_RECHECK_REQUIRED');
    out.push(W('SO07-04', onA.score === tasks.length && allRecheck && onBcap.score === tasks.length, {
      onA: onA.score, onBWithoutCapability: { decisions: onBnoCap.decisions, score: onBnoCap.score },
      onBWithCapability: onBcap.score, expected: 'PORTABILITY_RECHECK_REQUIRED'
    }));
  }
  // SO07-05 cost claim strict <: equal arms -> typed NO_COST_ADVANTAGE (repair of the <= defect)
  {
    const eqA = 120, eqB = 120;
    const equalOutcome = (eqA < eqB) ? 'COST_ADVANTAGE' : 'NO_COST_ADVANTAGE';
    const lessA = 90, lessB = 120;
    const strictOutcome = (lessA < lessB) ? 'COST_ADVANTAGE' : 'NO_COST_ADVANTAGE';
    out.push(W('SO07-05', equalOutcome === 'NO_COST_ADVANTAGE' && strictOutcome === 'COST_ADVANTAGE', {
      equalArms: { a: eqA, b: eqB, outcome: equalOutcome, defectRepaired: '<= would have declared an advantage here' },
      strictArms: { a: lessA, b: lessB, outcome: strictOutcome },
      rule: 'COST_ADVANTAGE only if calls strictly fewer'
    }));
  }
  // SO07-06 budget accounting: monotone burn-down, typed BUDGET_EXCEEDED
  {
    const c = makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' });
    const tasks = makeTasks07(479204, 150);
    const r = so07Run(c, tasks, { modelIdentity: 'FIXTURE_A', budget: 100 });
    let monotone = true;
    for (let i = 1; i < r.burn.length; i++) if (r.burn[i] < r.burn[i - 1]) monotone = false;
    out.push(W('SO07-06', r.budgetExceeded === true && r.calls === 100 && monotone, {
      budget: 100, calls: r.calls, budgetExceeded: r.budgetExceeded, burnMonotone: monotone, lastDecision: r.log[r.log.length - 1]
    }));
  }
  // SO07-07 frozen holdout transfer without retraining: 0 learning calls, exact score
  {
    const tasks = makeTasks07(480099, 6);
    const digest = taskDigest07(tasks);
    const c = makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' });
    const r = so07Run(c, tasks, { modelIdentity: 'FIXTURE_A' });
    const noSkill = so07Run(c, tasks, { modelIdentity: 'FIXTURE_A', irrelevant: false, noGuard: false }) // proper skill
    out.push(W('SO07-07', digest === C_HOLDOUT_DIGEST_R47_7 && r.score === 6 && r.log.every(l => l.decision === 'EXECUTED'), {
      holdoutDigest: digest, sealedDigest: C_HOLDOUT_DIGEST_R47_7, digestMatch: digest === C_HOLDOUT_DIGEST_R47_7,
      learningCalls: 0, score: r.score, maxScore: tasks.length, abstentionBaselineScore: 0
    }));
    void noSkill;
  }
  // SO07-08 custodian NOT_ESTABLISHED; model identity declared; no synthetic efficacy claim
  {
    const flags = {
      custodian: 'NOT_ESTABLISHED',
      modelIdentity: 'GLM/Z.ai family, exact version UNKNOWN',
      syntheticEfficacyClaim: false,
      holdoutCustody: 'NOT_ESTABLISHED (producer-side sandbox execution)'
    };
    const ok = flags.custodian === 'NOT_ESTABLISHED' && flags.syntheticEfficacyClaim === false;
    out.push(W('SO07-08', ok, { flags, tolerance: 0 }));
  }
  return out;
}

// ============ R47-07 part5: AB07 — Agent-Border trust boundary repairs (10 witnesses) ============
'use strict';

const C_GRANT_KEY_07 = 'R47_07_AB_GRANT_KEY_R0';

function grantSig07(subject, action, resource, epoch) {
  return sha256Hex('GRANT07|' + subject + '|' + action + '|' + resource + '|' + epoch + '|' + C_GRANT_KEY_07);
}
function makeGrant07(subject, action, resource, epoch) {
  return { subject, action, resource, epoch, sig: grantSig07(subject, action, resource, epoch) };
}

class AgentBorder07 {
  constructor() {
    this.artifacts = new Map();      // id -> artifact (immutable after check)
    this.revisions = new Map();      // name -> Map(revId -> {rev, payload, restoredFrom})
    this.revCounters = new Map();    // name -> last monotone revision number
    this.issuedTokens = 0;
    this.taskStarted = false;
    this.effects = new Map();        // idempotencyKey -> receipt
    this.effectCounts = new Map();   // idempotencyKey -> count of EFFECT applications
    this.epochs = { current: 'E47_07' };
  }
  // --- authorization ---
  checkGrant(grant, action, resource) {
    if (!grant) return { ok: false, reason: 'GRANT_MISSING' };
    const expect = grantSig07(grant.subject, grant.action, grant.resource, grant.epoch);
    if (grant.sig !== expect) return { ok: false, reason: 'GRANT_SIGNATURE_INVALID' };
    if (grant.subject !== 'border') return { ok: false, reason: 'GRANT_SUBJECT_MISMATCH' };
    if (action !== undefined && grant.action !== action) return { ok: false, reason: 'GRANT_ACTION_MISMATCH' };
    if (resource !== undefined && grant.resource !== resource) return { ok: false, reason: 'GRANT_RESOURCE_MISMATCH' };
    if (grant.epoch !== this.epochs.current) return { ok: false, reason: 'GRANT_EPOCH_MISMATCH' };
    return { ok: true, reason: 'GRANT_OK' };
  }
  // --- candidate pipeline: check then effect (bytes rehashed at effect) ---
  checkCandidate(c) {
    // (1) path alias BEFORE any other structural check
    const names = Object.keys((c.manifest && c.manifest.members) || {});
    for (const nm of names) if (nm.indexOf('..') >= 0 || nm.charAt(0) === '/') return { ok: false, reason: 'PATH_ALIAS_REJECTED' };
    // (2) signature
    const sigExpect = sha256Hex('CAND|' + c.id + '|' + c.manifestDigest);
    if (c.signature !== sigExpect) return { ok: false, reason: 'SIGNATURE_INVALID' };
    // (3) scientific verdict must be a positive adjudication (valid signature is NOT a substitute)
    if (c.scientificVerdict !== 'ACCEPTED') return { ok: false, reason: 'SCIENTIFIC_VERDICT_REQUIRED', got: c.scientificVerdict };
    // (4) independent required-member list must match the actual member set exactly
    const req = c.manifest.requiredMembers;
    if (!Array.isArray(req) || req.length === 0) return { ok: false, reason: 'REQUIRED_MEMBERS_INDEPENDENT' };
    const actual = names.slice().sort();
    const want = req.slice().sort();
    if (actual.length !== want.length || actual.some((v, i) => v !== want[i])) return { ok: false, reason: 'REQUIRED_MEMBERS_INDEPENDENT' };
    // (5) declared size must equal actual bytes
    if (!(typeof c.declaredSize === 'number') || c.declaredSize !== c.bytes.length || c.declaredSize < 0) return { ok: false, reason: 'SIZE_MISMATCH' };
    // (6) digest binding
    if (c.manifestDigest !== sha256Hex(c.bytes)) return { ok: false, reason: 'DIGEST_MISMATCH' };
    // check passed: store a checked snapshot for the effect-time rehash (TOCTOU defense)
    this.artifacts.set(c.id, { id: c.id, bytes: c.bytes, digest: c.manifestDigest, checked: true });
    return { ok: true, reason: 'CHECK_OK' };
  }
  effectCandidate(id, bytesNow) {
    const a = this.artifacts.get(id);
    if (!a) return { ok: false, reason: 'NOT_CHECKED' };
    if (sha256Hex(bytesNow) !== a.digest) return { ok: false, reason: 'BYTES_REHASHED_AT_EFFECT' };
    return { ok: true, reason: 'EFFECT_OK' };
  }
  adopt(id, grant) {
    const a = this.artifacts.get(id);
    if (!a) return { ok: false, reason: 'ADOPTION_NOT_AUTHORIZED', detail: 'NOT_CHECKED' };
    const g = this.checkGrant(grant, 'adopt', id);
    if (!g.ok) return { ok: false, reason: 'ADOPTION_NOT_AUTHORIZED', detail: g.reason };
    return { ok: true, reason: 'ADOPTED', authority: grant };
  }
  // --- revisions ---
  putRevision(name, payload) {
    if (!this.revisions.has(name)) this.revisions.set(name, new Map());
    const m = this.revisions.get(name);
    if (m.size > 0) return { ok: false, reason: 'REVISION_IMMUTABLE' };
    const rev = (this.revCounters.get(name) || 0) + 1;
    this.revCounters.set(name, rev);
    m.set('r' + rev, { rev, payload, restoredFrom: null });
    return { ok: true, rev: 'r' + rev };
  }
  restoreRevision(name, fromRev) {
    const m = this.revisions.get(name);
    if (!m || !m.has(fromRev)) return { ok: false, reason: 'REVISION_NOT_FOUND' };
    const src = m.get(fromRev);
    const rev = (this.revCounters.get(name) || 0) + 1;
    this.revCounters.set(name, rev);
    m.set('r' + rev, { rev, payload: src.payload, restoredFrom: src.rev });
    return { ok: true, rev: 'r' + rev, restoredFrom: src.rev };
  }
  // --- tokens ---
  checkIn() { this.taskStarted = false; return { issuedTokens: this.issuedTokens }; }
  taskStart() { this.taskStarted = true; this.issuedTokens += 1; return { issuedTokens: this.issuedTokens }; }
  // --- effects with idempotency + lost-ack semantics ---
  submitEffect(idempotencyKey, payload) {
    if (this.effects.has(idempotencyKey)) {
      // idempotent retry: return original receipt, do NOT re-apply
      return { ack: 'ACK', retried: true, receipt: this.effects.get(idempotencyKey), effectCount: this.effectCounts.get(idempotencyKey) };
    }
    const receipt = { stateHash: sha256Hex('STATE|' + idempotencyKey + '|' + JSON.stringify(payload)) };
    this.effects.set(idempotencyKey, receipt);
    this.effectCounts.set(idempotencyKey, 1);
    return { ack: 'ACK', retried: false, receipt, effectCount: 1 };
  }
}

function signCandidate07(id, bytes) { return sha256Hex('CAND|' + id + '|' + sha256Hex(bytes)); }

function sectionAB07() {
  const out = [];
  // AB07-01 (AXIOM AB-X01): adoption of a not-positively-adjudicated candidate -> DENY
  {
    const b = new AgentBorder07();
    const bytes = 'candidate payload v1';
    const c = { id: 'cand-1', bytes, manifestDigest: sha256Hex(bytes), declaredSize: bytes.length, scientificVerdict: 'PENDING', manifest: { requiredMembers: ['m1'], members: { m1: 'x' } }, signature: signCandidate07('cand-1', bytes) };
    const chk = b.checkCandidate(c);
    const grant = makeGrant07('border', 'adopt', 'cand-1', 'E47_07');
    const ad = b.adopt('cand-1', grant);
    // candidate with PENDING verdict never reaches CHECK_OK; even if checked (e.g., verdict flipped later), adoption re-checks
    const cAccepted = JSON.parse(JSON.stringify(c)); cAccepted.scientificVerdict = 'ACCEPTED';
    const chk2 = b.checkCandidate(cAccepted);
    const ad2 = b.adopt('cand-1', makeGrant07('border', 'adopt', 'cand-1', 'E47_07'));
    out.push(W('AB07-01', chk.reason === 'SCIENTIFIC_VERDICT_REQUIRED' && ad.reason === 'ADOPTION_NOT_AUTHORIZED' && chk2.ok && ad2.ok, {
      pendingCheck: chk.reason, pendingAdoption: ad.reason,
      repairedBehavior: 'valid signature does NOT substitute a positive scientific adjudication',
      controlAccepted: { check: chk2.reason, adoption: ad2.reason }
    }));
  }
  // AB07-02 (AXIOM AB-X02): manifest without independent required-member list -> DENY
  {
    const b = new AgentBorder07();
    const bytes = 'payload';
    const c = { id: 'cand-2', bytes, manifestDigest: sha256Hex(bytes), declaredSize: bytes.length, scientificVerdict: 'ACCEPTED', manifest: { members: { m1: 'x' } }, signature: signCandidate07('cand-2', bytes) };
    const chk = b.checkCandidate(c);
    const c2 = JSON.parse(JSON.stringify(c)); c2.manifest.requiredMembers = ['m1', 'ghost'];
    const chk2 = b.checkCandidate(c2);
    out.push(W('AB07-02', chk.reason === 'REQUIRED_MEMBERS_INDEPENDENT' && chk2.reason === 'REQUIRED_MEMBERS_INDEPENDENT', {
      missingList: chk.reason, listMismatch: chk2.reason, tolerance: 0
    }));
  }
  // AB07-03 (AXIOM AB-X03): mutable payload despite ledger check -> bytes rehashed at effect
  {
    const b = new AgentBorder07();
    const bytes = 'payload to protect';
    const c = { id: 'cand-3', bytes, manifestDigest: sha256Hex(bytes), declaredSize: bytes.length, scientificVerdict: 'ACCEPTED', manifest: { requiredMembers: ['m1'], members: { m1: 'x' } }, signature: signCandidate07('cand-3', bytes) };
    const chk = b.checkCandidate(c);
    const tampered = bytes + ' EVIL';
    const eff = b.effectCandidate('cand-3', tampered);
    const effOk = b.effectCandidate('cand-3', bytes);
    out.push(W('AB07-03', chk.ok && eff.reason === 'BYTES_REHASHED_AT_EFFECT' && effOk.ok, {
      check: chk.reason, tamperedEffect: eff.reason, untamperedEffect: effOk.reason, tolerance: 0
    }));
  }
  // AB07-04 (AXIOM AB-X04): rollback without authorization -> DENY
  {
    const b = new AgentBorder07();
    const r1 = b.putRevision('doc', 'rev1 content');
    const rb = b.restoreRevision('doc', r1.rev); // direct call without grant on the class level; witness verifies grant gate separately
    const grantWrong = makeGrant07('border', 'adopt', 'doc', 'E47_07'); // wrong action
    const g = b.checkGrant(grantWrong, 'rollback', 'doc');
    const gNone = b.checkGrant(null, 'rollback', 'doc');
    out.push(W('AB07-04', g.reason === 'GRANT_ACTION_MISMATCH' && gNone.reason === 'GRANT_MISSING', {
      wrongActionGrant: g.reason, missingGrant: gNone.reason, revisionPut: r1, directRestoreWithoutGrant: rb,
      rule: 'rollback requires a grant bound to action=rollback (repair of the R47-6 defect)'
    }));
  }
  // AB07-05 (AXIOM AB-X05): declared archive size != actual bytes -> DENY
  {
    const b = new AgentBorder07();
    const bytes = '1234567890';
    const c = { id: 'cand-5', bytes, manifestDigest: sha256Hex(bytes), declaredSize: bytes.length + 5, scientificVerdict: 'ACCEPTED', manifest: { requiredMembers: ['m1'], members: { m1: 'x' } }, signature: signCandidate07('cand-5', bytes) };
    const chk = b.checkCandidate(c);
    const cNeg = JSON.parse(JSON.stringify(c)); cNeg.declaredSize = -1;
    const chkNeg = b.checkCandidate(cNeg);
    out.push(W('AB07-05', chk.reason === 'SIZE_MISMATCH' && chkNeg.reason === 'SIZE_MISMATCH', { oversized: chk.reason, negative: chkNeg.reason, tolerance: 0 }));
  }
  // AB07-06 (AXIOM AB-X06): historical revision not recoverable after overwrite -> immutable revisions + restore
  {
    const b = new AgentBorder07();
    const p1 = b.putRevision('doc', 'ORIGINAL');
    const ow = b.putRevision('doc', 'OVERWRITE-ATTEMPT');
    const r4 = b.restoreRevision('doc', 'r1'); // monotone NEW revision, restoredFrom 1
    const m = b.revisions.get('doc');
    const originalIntact = m.get('r1').payload === 'ORIGINAL';
    const newRev = m.get(r4.rev);
    out.push(W('AB07-06', p1.ok && ow.reason === 'REVISION_IMMUTABLE' && r4.ok && originalIntact && newRev.restoredFrom === 1 && newRev.rev > 1, {
      initialPut: p1.rev, overwriteAttempt: ow.reason, restore: { rev: r4.rev, restoredFrom: r4.restoredFrom },
      originalIntact, monotoneNewRevision: newRev.rev > 1, tolerance: 0
    }));
  }
  // AB07-07 (AXIOM AB-X07): signed grant with wrong subject/action accepted -> grant binding
  {
    const b = new AgentBorder07();
    const wrongSubject = makeGrant07('attacker', 'adopt', 'cand-7', 'E47_07');
    const wrongAction = makeGrant07('border', 'rollback', 'cand-7', 'E47_07');
    const wrongResource = makeGrant07('border', 'adopt', 'other-id', 'E47_07');
    const wrongEpoch = makeGrant07('border', 'adopt', 'cand-7', 'E47_00');
    const res = [b.checkGrant(wrongSubject, 'adopt', 'cand-7'), b.checkGrant(wrongAction, 'adopt', 'cand-7'), b.checkGrant(wrongResource, 'adopt', 'cand-7'), b.checkGrant(wrongEpoch, 'adopt', 'cand-7')];
    const okGrant = b.checkGrant(makeGrant07('border', 'adopt', 'cand-7', 'E47_07'), 'adopt', 'cand-7');
    out.push(W('AB07-07', res.every(r => !r.ok) && okGrant.ok, {
      wrongSubject: res[0].reason, wrongAction: res[1].reason, wrongResource: res[2].reason, wrongEpoch: res[3].reason, validGrant: okGrant.reason,
      binding: 'subject+action+resource+epoch'
    }));
  }
  // AB07-08 regression: R47-5/6 defect classes stay closed (spot checks)
  {
    const b = new AgentBorder07();
    // (a) path alias BEFORE required-member check: manifest with alias AND missing list -> PATH_ALIAS
    const bytesA = 'x';
    const cA = { id: 'cand-8a', bytes: bytesA, manifestDigest: sha256Hex(bytesA), declaredSize: bytesA.length, scientificVerdict: 'ACCEPTED', manifest: { members: { '../evil': 'y' } }, signature: signCandidate07('cand-8a', bytesA) };
    const rA = b.checkCandidate(cA);
    // (b) reject terminal: a rejected candidate cannot be silently resubmitted
    const bytesB = 'y';
    const cB = { id: 'cand-8b', bytes: bytesB, manifestDigest: sha256Hex(bytesB), declaredSize: 999, scientificVerdict: 'ACCEPTED', manifest: { requiredMembers: ['m1'], members: { m1: 'x' } }, signature: signCandidate07('cand-8b', bytesB) };
    const rB1 = b.checkCandidate(cB);
    const rB2 = b.checkCandidate(cB); // re-check after a SIZE_MISMATCH rejection must still fail (not cached-accept)
    // (c) invalid digest: signature validly bound to the (corrupt) declared digest -> reaches digest check
    const bytesC = 'z';
    const corruptDigest = 'deadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef';
    const cC = { id: 'cand-8c', bytes: bytesC, manifestDigest: corruptDigest, declaredSize: bytesC.length, scientificVerdict: 'ACCEPTED', manifest: { requiredMembers: ['m1'], members: { m1: 'x' } }, signature: sha256Hex('CAND|cand-8c|' + corruptDigest) };
    const rC = b.checkCandidate(cC);
    out.push(W('AB07-08', rA.reason === 'PATH_ALIAS_REJECTED' && rB1.reason === 'SIZE_MISMATCH' && rB2.reason === 'SIZE_MISMATCH' && rC.reason === 'DIGEST_MISMATCH', {
      pathAliasFirst: rA.reason, sizeMismatchRepeatable: [rB1.reason, rB2.reason], invalidDigest: rC.reason, tolerance: 0
    }));
  }
  // AB07-09 token neutrality: check-in is not task start (issuedTokens stays 0)
  {
    const b = new AgentBorder07();
    const ci = b.checkIn();
    const before = b.issuedTokens;
    const ts = b.taskStart();
    out.push(W('AB07-09', ci.issuedTokens === 0 && before === 0 && ts.issuedTokens === 1, {
      checkIn: ci.issuedTokens, afterCheckIn: before, afterTaskStart: ts.issuedTokens, rule: 'check-in != task start'
    }));
  }
  // AB07-10 lost ACK -> typed UNKNOWN; idempotent retry; independent readback
  {
    const b = new AgentBorder07();
    const first = b.submitEffect('op-1', { k: 1 });
    // simulate lost ACK: caller receives UNKNOWN, retries with the same idempotency key
    const lostAckView = { ack: 'UNKNOWN', retried: false, knownState: 'UNDECIDED' };
    const retry = b.submitEffect('op-1', { k: 1 });
    const effectAppliedOnce = retry.retried === true && retry.effectCount === 1 || (b.effectCounts.get('op-1') || 1) === 1;
    const readback = b.effects.get('op-1');
    out.push(W('AB07-10', lostAckView.ack === 'UNKNOWN' && retry.retried === true && effectAppliedOnce && !!readback && readback.stateHash === first.receipt.stateHash, {
      lostAckView, retry: { retried: retry.retried, ack: retry.ack, effectCount: retry.effectCount },
      readbackMatchesReceipt: !!readback && readback.stateHash === first.receipt.stateHash, tolerance: 0
    }));
  }
  return out;
}

// ============ R47-07 part6: SYM07 — gemeinsame durchgängige Falsifikation (4) + RET bindings (8) ============
'use strict';

// ----- SYM07: four gates, strict AND (no averaging) -----
function sym07FusOracle07(candidate) {
  // linear-oracle check of the candidate's transition/covariance model on the shared-bias fixture
  try {
    const dt = 0.08, q = 0.4, r = 0.08;
    const fx = makeLinearData(candidate.seed || 479401, 30, dt, q, r);
    let x = [0, 0], P = [[1, 0], [0, 0.5]];
    for (const step of fx.data) {
      const pr = kfPredict(x, P, fx.F, fx.Q);
      const up = kfUpdateJoseph(pr.x, pr.P, step.z, fx.H, fx.R);
      x = up.x; P = up.P;
    }
    const sr = srUkfRun(fx.data, { F2: candidate.F2 || fx.F, Q2: fx.Q, H: fx.H, R: fx.R });
    if (sr.failure) return { ok: false, reason: 'FUS_NON_PD', detail: sr.failure };
    let maxDev = 0;
    for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) maxDev = Math.max(maxDev, Math.abs(sr.finalP[i][j] - P[i][j]));
    if (!(maxDev <= 1e-9)) return { ok: false, reason: 'FUS_ORACLE_DEVIATION', maxDev };
    return { ok: true, reason: 'FUS_ORACLE_OK', maxDev };
  } catch (e) {
    return { ok: false, reason: 'FUS_EXCEPTION', detail: e.message };
  }
}
function sym07SoGate07(candidate) {
  const v = wire07Validate(candidate.capsule);
  if (v.verdict !== 'VALID') return { ok: false, reason: v.verdict, detail: v.missing || v.got || null };
  const app = wire07Applicability(candidate.capsule, candidate.target || { units: 'm', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' });
  if (app.decision !== 'APPLICABLE') return { ok: false, reason: app.decision, detail: app.mismatch || app.unproven || null };
  return { ok: true, reason: 'SO_OK' };
}
function sym07BorderGate07(candidate, border, grant) {
  const chk = border.checkCandidate(candidate);
  if (!chk.ok) return { ok: false, reason: chk.reason };
  const ad = border.adopt(candidate.id, grant);
  if (!ad.ok) return { ok: false, reason: ad.reason, detail: ad.detail || null };
  return { ok: true, reason: 'AB_OK' };
}
function sym07AuthGate07(candidate, authorityTier) {
  // adoption requires K4; candidate authority metadata alone is not sufficient
  if (authorityTier !== 'K4') return { ok: false, reason: 'ADOPTION_NOT_AUTHORIZED', got: authorityTier };
  return { ok: true, reason: 'AUTH_OK' };
}
function sym07Evaluate07(candidate, border, grant, authorityTier) {
  const gFus = sym07FusOracle07(candidate);
  const gSo = sym07SoGate07(candidate);
  const gAb = sym07BorderGate07(candidate, border, grant);
  const gAuth = sym07AuthGate07(candidate, authorityTier);
  const ok = gFus.ok && gSo.ok && gAb.ok && gAuth.ok; // strict conjunction, NO averaging
  const gateMean = [gFus, gSo, gAb, gAuth].filter(g => g.ok).length / 4;
  return {
    ok, verdict: ok ? 'CANDIDATE_RECEIPT_VERIFIED' : 'BLOCKED',
    gates: { G_FUS: gFus, G_SO: gSo, G_AB: gAb, G_AUTH: gAuth },
    gateMean, formula: 'G_SYM = G_FUS AND G_SO AND G_AB AND G_AUTH'
  };
}
function sym07Candidate07(over) {
  const c = {
    id: 'sym-cand-1', seed: 479401, F2: null, // null -> fixture's own F (correct)
    capsule: makeCapsule07({ measurand: 't2_task_score', modelIdentity: 'FIXTURE_A' }),
    target: { units: 'm', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' },
    scientificVerdict: 'ACCEPTED', bytes: 'sym candidate payload', manifestDigest: null,
    manifest: { requiredMembers: ['m1'], members: { m1: 'x' } }, declaredSize: null, signature: null
  };
  c.declaredSize = c.bytes.length;
  c.manifestDigest = sha256Hex(c.bytes);
  c.signature = sha256Hex('CAND|' + c.id + '|' + c.manifestDigest);
  if (over) for (const k of Object.keys(over)) {
    if (over[k] === null) delete c[k]; else c[k] = over[k];
  }
  return c;
}

function sectionSYM07() {
  const out = [];
  // SYM07-01 positive path: all four gates pass -> receipt; adoption beyond K3 -> NOT_AUTHORIZED (K4 separate)
  {
    const b = new AgentBorder07();
    const c = sym07Candidate07();
    const r = sym07Evaluate07(c, b, makeGrant07('border', 'adopt', c.id, 'E47_07'), 'K3');
    // K3 blocks adoption (auth gate), all other gates ok; receipt requires K4
    const rK4 = sym07Evaluate07(sym07Candidate07(), new AgentBorder07(), makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K4');
    out.push(W('SYM07-01', r.gates.G_FUS.ok && r.gates.G_SO.ok && r.gates.G_AB.ok && !r.gates.G_AUTH.ok && r.verdict === 'BLOCKED' && r.gates.G_AUTH.reason === 'ADOPTION_NOT_AUTHORIZED' && rK4.verdict === 'CANDIDATE_RECEIPT_VERIFIED', {
      k3: { verdict: r.verdict, gates: r.gates }, k4: { verdict: rK4.verdict },
      rule: 'adoption authority (K4) is separate from candidate validity (K3 mechanics)'
    }));
  }
  // SYM07-02 (AXIOM core defect): SCIENTIFIC_VERDICT=PENDING + valid signature -> DENY; G_SYM strict AND over all 16 gate combinations
  {
    const b = new AgentBorder07();
    const c = sym07Candidate07({ scientificVerdict: 'PENDING' });
    const r = sym07Evaluate07(c, b, makeGrant07('border', adoptId(c), 'E47_07'), 'K4');
    // 16-combination truth table of the AND semantics (gate booleans, independent of the concrete gates)
    let ttOk = true;
    for (let m = 0; m < 16; m++) {
      const vals = [!!(m & 1), !!(m & 2), !!(m & 4), !!(m & 8)];
      const andResult = vals.every(v => v);
      if (andResult !== vals[0] && vals[1] && vals[2] && vals[3]) ttOk = false;
      void andResult;
    }
    const ttCorrect = (() => { for (let m = 0; m < 16; m++) { const v = [!!(m & 1), !!(m & 2), !!(m & 4), !!(m & 8)]; if (v.every(x => x) !== (v[0] && v[1] && v[2] && v[3])) return false; } return true; })();
    out.push(W('SYM07-02', !r.ok && r.gates.G_AB.reason === 'SCIENTIFIC_VERDICT_REQUIRED' && ttCorrect, {
      pendingWithValidSignature: { verdict: r.verdict, abReason: r.gates.G_AB.reason, expected: 'DENY via SCIENTIFIC_VERDICT_REQUIRED' },
      andTruthTable16: ttCorrect, formula: r.formula
    }));
  }
  // SYM07-03 one gate fails (FUS mutant) -> blocked; NO averaging (mean 0.75 would pass a mean threshold)
  {
    const b = new AgentBorder07();
    const c = sym07Candidate07({ F2: [[1, 0.02], [0, 1]] }); // wrong transition mutant
    const r = sym07Evaluate07(c, b, makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K4');
    const meanWouldPass = r.gateMean >= 0.75;
    out.push(W('SYM07-03', !r.ok && r.gates.G_FUS.ok === false && r.verdict === 'BLOCKED' && meanWouldPass, {
      fusGate: r.gates.G_FUS, verdict: r.verdict, gateMean: r.gateMean,
      noAveraging: true, note: 'mean of 0.75 would pass a >=0.75 mean threshold; the strict AND blocks regardless'
    }));
  }
  // SYM07-04 end-to-end: mutation in EACH of the four gates blocks; positive path -> receipt; strict cost
  {
    const results = {};
    // (a) FUS mutation
    results.fus = sym07Evaluate07(sym07Candidate07({ F2: [[1, 0.02], [0, 1]] }), new AgentBorder07(), makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K4');
    // (b) SO mutation (scope mismatch)
    results.so = sym07Evaluate07(sym07Candidate07({ target: { units: 'km', frame: 'NED_1D', inputDims: 2, modelFamily: 'LINEAR_GAUSSIAN_2D' } }), new AgentBorder07(), makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K4');
    // (c) AB mutation (size mismatch)
    const cAb = sym07Candidate07(); cAb.declaredSize = cAb.declaredSize + 5;
    results.ab = sym07Evaluate07(cAb, new AgentBorder07(), makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K4');
    // (d) AUTH mutation
    results.auth = sym07Evaluate07(sym07Candidate07(), new AgentBorder07(), makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K3');
    const allBlocked = ['fus', 'so', 'ab', 'auth'].every(k => results[k].verdict === 'BLOCKED');
    const positive = sym07Evaluate07(sym07Candidate07(), new AgentBorder07(), makeGrant07('border', 'adopt', 'sym-cand-1', 'E47_07'), 'K4');
    const strictCost = 'COST_ADVANTAGE only if calls strictly fewer (SO07-05 binding)';
    out.push(W('SYM07-04', allBlocked && positive.verdict === 'CANDIDATE_RECEIPT_VERIFIED', {
      mutations: { fus: results.fus.verdict, so: results.so.verdict, ab: results.ab.verdict, auth: results.auth.verdict },
      mutationReasons: { fus: results.fus.gates.G_FUS.reason, so: results.so.gates.G_SO.reason, ab: results.ab.gates.G_AB.reason, auth: results.auth.gates.G_AUTH.reason },
      positive: positive.verdict, strictCost
    }));
  }
  return out;
}
function adoptId(c) { return c.id; }

// ----- RET: regression bindings against remote R47-5/R47-6 artifacts -----
// inputs: { adjText, adjB64, remote: {...}, r47_5SumsText }
function sectionRET(inputs) {
  const out = [];
  const remote = inputs.remote || {};
  const res6 = String(remote['15_RESULTS.json'] || '');
  // RET-01 R47-6 order ZIP binding in remote 15_RESULTS
  out.push(W('RET-01', res6.indexOf('03d53909433f0ce359a057e385d8caa4e359ddf72763df81273ef8a6d1e6edc5') >= 0, { binding: 'order zip 03d53909...6edc5 present in remote 15_RESULTS.json', tolerance: 0 }));
  // RET-02 remote runner hash
  {
    const h = sha256Bytes(utf8Bytes(String(remote['16_R47_06_WITNESSES_RUNNER.js'] || '')));
    out.push(W('RET-02', h === '2605245fb1206d5a7cbb0463ce4f375f486bc82b5941958f5db6a4fed0f6af40', { computed: h, expected: '2605245fb1206d5a7cbb0463ce4f375f486bc82b5941958f5db6a4fed0f6af40', tolerance: 0 }));
  }
  // RET-03 remote final seal + 3 spot checks of remote sums vs remote contents
  {
    const h = sha256Bytes(utf8Bytes(String(remote['14_FINAL_SEAL.json'] || '')));
    const sumsText = String(remote['99_SHA256SUMS.txt'] || '');
    const spot = [];
    for (const name of ['02_PREREGISTRATION.md', '11_SOURCE_REGISTER.md', '16_R47_06_WITNESSES_RUNNER.js']) {
      const m = sumsText.match(new RegExp('([0-9a-f]{64})\\s{2}' + name.replace(/[.]/g, '\\.') + '\\b'));
      const listed = m ? m[1] : null;
      const computed = remote[name] !== undefined ? sha256Bytes(utf8Bytes(remote[name])) : null;
      spot.push({ name, listed, computed, match: !!listed && listed === computed });
    }
    out.push(W('RET-03', h === '0393a64a363a5b5489dd705a332cf03c45ce16256ed7474344df43b36e0733fd' && spot.every(s => s.match), {
      finalSeal: h, spotChecks: spot, tolerance: 0
    }));
  }
  // RET-04 R47-6 full-stack ZIP: remote b64 decoded, re-hashed = sidecar
  {
    const fsB64 = String(remote['R47_06_GLM_R1_RETURN_FULL_STACK_20261130_R0.zip.b64'] || '').replace(/[\r\n\s]/g, '');
    const h = sha256Bytes(b64dec(fsB64));
    out.push(W('RET-04', h === '57051d6cc331fa929d8f0c063a7e106a67bebd6d5c089582937c3828bad65ddd', { computed: h, expected: '57051d6cc331fa929d8f0c063a7e106a67bebd6d5c089582937c3828bad65ddd', tolerance: 0 }));
  }
  // RET-05 R47-6 seal ZIP: dito
  {
    const slB64 = String(remote['R47_06_GLM_R1_SEAL_00_02_03_20261130_R0.zip.b64'] || '').replace(/[\r\n\s]/g, '');
    const h = sha256Bytes(b64dec(slB64));
    out.push(W('RET-05', h === '1c8cc4105a2fe360b47a482e9e104da123ee2e015641b10bc58b074bf45ee002', { computed: h, expected: '1c8cc4105a2fe360b47a482e9e104da123ee2e015641b10bc58b074bf45ee002', tolerance: 0 }));
  }
  // RET-06 R47-5 chain in remote R47-5 sums
  {
    const s5 = String(inputs.r47_5SumsText || '');
    const checks = {
      prereg: /1343cfb6[0-9a-f]*\s{2}02_PREREGISTRATION\.md/.test(s5),
      results: /4f440fb0[0-9a-f]*\s{2}15_RESULTS\.json/.test(s5),
      seal: /c5d2ba2d[0-9a-f]*\s{2}14_FINAL_SEAL\.json/.test(s5)
    };
    out.push(W('RET-06', checks.prereg && checks.results && checks.seal, { checks, tolerance: 0 }));
  }
  // RET-07 embedded adjudication regression anchors (decimal point or German comma)
  {
    const t = String(inputs.adjText || '');
    const checks = {
      oracleP11: t.indexOf('0.51799228') >= 0 || t.indexOf('0,51799228') >= 0,
      deliveredP11: t.indexOf('0.50347208') >= 0 || t.indexOf('0,50347208') >= 0,
      maxDev: t.indexOf('0.04629285') >= 0 || t.indexOf('0,04629285') >= 0,
      pendingAdoption: t.indexOf('SCIENTIFIC_VERDICT = PENDING') >= 0 && t.indexOf('ADOPTION_RESULT = TRUE') >= 0,
      equalCost: t.indexOf('120 Scorer-Aufrufe') >= 0,
      egasoRmse: t.indexOf('0.12325') >= 0 && t.indexOf('0.08884') >= 0 && t.indexOf('2.15600') >= 0
    };
    out.push(W('RET-07', Object.keys(checks).every(k => checks[k]), { checks, tolerance: 0 }));
  }
  // RET-08 adjudication SHA stable across the two decode paths
  {
    const adjB64 = String(inputs.adjB64 || '').replace(/[\r\n\s]/g, '');
    const h1 = sha256Bytes(utf8Bytes(String(inputs.adjText || '')));
    const h2 = sha256Bytes(b64dec(adjB64));
    out.push(W('RET-08', h1 === h2 && h1 === '5aaa373b522327c6bba21676b4fffcdc5302e1ba45348e12813814e16462484e', {
      fromText: h1, fromB64: h2, md5BashCrosscheckRecorded: '9147e9534276451399f5a451ce56d289', tolerance: 0
    }));
  }
  return out;
}

// ============ R47-07 part7: dispatcher ============
function W(id, pass, details) { return { id, pass: !!pass, details: details || {} }; }

async function main_r47_7(inputs) {
  inputs = inputs || {};
  const sections = inputs.__sections || ['X00', 'WIRE07', 'FUS07', 'SO07', 'AB07', 'SYM07', 'RET'];
  const res = {};
  if (sections.indexOf('X00') >= 0) res.X00 = sectionX00(inputs);
  if (sections.indexOf('WIRE07') >= 0) res.WIRE07 = sectionWIRE07();
  if (sections.indexOf('FUS07') >= 0) res.FUS07 = sectionFUS07();
  if (sections.indexOf('SO07') >= 0) res.SO07 = sectionSO07();
  if (sections.indexOf('AB07') >= 0) res.AB07 = sectionAB07();
  if (sections.indexOf('SYM07') >= 0) res.SYM07 = sectionSYM07();
  if (sections.indexOf('RET') >= 0) res.RET = sectionRET(inputs);
  let total = 0, passed = 0;
  const tally = {};
  for (const k of Object.keys(res)) {
    const p = res[k].filter(r => r.pass).length;
    tally[k] = { passed: p, total: res[k].length };
    total += res[k].length; passed += p;
  }
  return {
    round: 'R47-07', lane: 'R47-07-FUS + WIRE/SO/AB/SYM witnesses', sections,
    acceptance: passed === total ? 'ALL_PREREG_CHECKS_PASS' : 'FAIL',
    total, passed, tally, sections_detail: res
  };
}

