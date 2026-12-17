package nexus.r8

import java.util.Random
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.sqrt

/** Typed numeric-limit rejections (P1.E). Never a false success with degenerate covariance. */
sealed class CalibOutcome {
    data class Ok(val theta: DoubleArray, val cov: DoubleArray, val sse: Double, val rank: Int, val df: Int,
                  val condition: Double, val sigmaUsed: Double, val sigmaKnown: Boolean) : CalibOutcome()
    data class Reject(val reason: String, val detail: String) : CalibOutcome()
}

object Calib {
    const val MAX_COND = 1e12
    const val REL_TOL = 1e-9

    fun buildDesign(velocities: List<DoubleArray>): Array<DoubleArray> {
        // row-major 12-parameter accel model y = M v + b: row = [vx,vy,vz, 0,0,0, 0,0,0, 1(placed per axis)]
        val X = Array(velocities.size * 3) { DoubleArray(12) }
        for ((i, v) in velocities.withIndex()) {
            for (axis in 0..2) {
                val row = X[i * 3 + axis]
                for (k in 0..2) row[axis * 3 + k] = v[k]
                row[9 + axis] = 1.0
            }
        }
        return X
    }

    fun multiply(X: Array<DoubleArray>, theta: DoubleArray): DoubleArray = DoubleArray(X.size) { i ->
        var s = 0.0; for (j in theta.indices) s += X[i][j] * theta[j]; s
    }

    /** Householder QR least squares with typed rank/condition diagnostics. */
    fun solveQr(Xin: Array<DoubleArray>, y: DoubleArray, knownSigma: Double?): CalibOutcome {
        val n = Xin.size; val p = Xin[0].size
        if (n < p) return CalibOutcome.Reject("RANK_DEFICIENT", "n=$n < p=$p")
        for (row in Xin) for (v in row) if (!v.isFinite()) return CalibOutcome.Reject("NONFINITE_INPUT", "X")
        for (v in y) if (!v.isFinite()) return CalibOutcome.Reject("NONFINITE_INPUT", "y")
        if (knownSigma != null) {
            if (!knownSigma.isFinite() || knownSigma <= 0.0) return CalibOutcome.Reject("INVALID_SIGMA", "sigma=$knownSigma")
            val s2 = knownSigma * knownSigma
            if (!s2.isFinite()) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma^2 overflow: sigma=$knownSigma")
            if (s2 == 0.0) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma^2 underflow to 0: sigma=$knownSigma")
        }
        val A = Array(n) { DoubleArray(p + 1) }; for (i in 0 until n) { for (j in 0 until p) A[i][j] = Xin[i][j]; A[i][p] = y[i] }
        // Householder
        var rank = 0
        val diag = DoubleArray(p)
        for (k in 0 until p) {
            var norm = 0.0
            for (i in k until n) norm += A[i][k] * A[i][k]
            norm = sqrt(norm)
            if (norm == 0.0) { diag[k] = 0.0; continue }
            rank += 1
            val alpha = if (A[k][k] > 0) -norm else norm
            diag[k] = alpha
            val v = DoubleArray(n)
            for (i in k until n) v[i] = if (i == k) A[k][k] - alpha else A[i][k]
            var vnorm2 = 0.0; for (i in k until n) vnorm2 += v[i] * v[i]
            if (vnorm2 != 0.0) {
                for (j in k..p) {
                    var dot = 0.0
                    for (i in k until n) dot += v[i] * A[i][j]
                    val f = 2.0 * dot / vnorm2
                    for (i in k until n) A[i][j] -= f * v[i]
                }
            }
        }
        val maxDiag = diag.maxOf { abs(it) }
        val rankTol = maxDiag * 1e-13
        for (k in 0 until p) if (abs(diag[k]) < rankTol) return CalibOutcome.Reject("RANK_DEFICIENT", "pivot $k below tolerance")
        if (rank < p) return CalibOutcome.Reject("RANK_DEFICIENT", "rank=$rank p=$p")
        // back substitution on R (p x p upper) with rhs Q^T y stored in A[..][p]
        val theta = DoubleArray(p)
        for (i in p - 1 downTo 0) {
            var s = A[i][p]
            for (j in i + 1 until p) s -= A[i][j] * theta[j]
            if (diag[i] == 0.0) return CalibOutcome.Reject("RANK_DEFICIENT", "zero pivot at $i")
            theta[i] = s / diag[i]
        }
        var sse = 0.0
        for (i in p until n) sse += A[i][p] * A[i][p]
        for (i in 0 until p) { var s = 0.0; for (j in 0 until p) s += A[i][j] * theta[j]; sse += (s - A[i][p]) * (s - A[i][p]) }
        // R^-1 (upper triangular inverse) for covariance
        val Rinv = Array(p) { DoubleArray(p) }
        for (col in 0 until p) {
            Rinv[col][col] = 1.0 / diag[col]
            for (row in col - 1 downTo 0) {
                var s = 0.0
                for (k in row + 1..col) s += A[row][k] * Rinv[k][col]
                Rinv[row][col] = -s / diag[row]
            }
        }
        // Sigma = sigma^2 * R^-1 R^-T  (full, including off-diagonals)
        val sigma2 = knownSigma?.let { it * it } ?: run {
            val df = n - rank
            if (df <= 0) return CalibOutcome.Reject("NO_DF", "df<=0")
            sse / df
        }
        if (!sigma2.isFinite() || sigma2 < 0.0) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma2=$sigma2")
        if (sigma2 == 0.0 && knownSigma != null) return CalibOutcome.Reject("NUMERIC_LIMIT", "sigma2 underflow")
        val cov = DoubleArray(p * p)
        for (i in 0 until p) for (j in 0 until p) {
            var s = 0.0
            for (k in max(i, j) until p) s += Rinv[i][k] * Rinv[j][k]
            cov[i * p + j] = sigma2 * s
        }
        val xtx = Array(p) { i -> DoubleArray(p) { j -> var s = 0.0; for (r in 0 until n) s += Xin[r][i] * Xin[r][j]; s } }
        val eig = jacobiEigenvalues(xtx)
        val cond = if (eig.min() <= 0.0) Double.POSITIVE_INFINITY else eig.max() / eig.min()
        if (!cond.isFinite() || cond > MAX_COND) return CalibOutcome.Reject("NUMERIC_LIMIT", "condition=$cond exceeds $MAX_COND")
        return CalibOutcome.Ok(theta, cov, sse, rank, n - rank, cond, sigma2, knownSigma != null)
    }

    /** Independent reference: Jacobi eigendecomposition of X^T X (normal-equation oracle). */
    fun jacobiEigenvalues(input: Array<DoubleArray>): DoubleArray {
        val p = input.size
        val a = Array(p) { i -> DoubleArray(p) { j -> input[i][j] } }
        for (iter in 0 until 200) {
            var off = 0.0
            for (i in 0 until p) for (j in i + 1 until p) off += a[i][j] * a[i][j]
            if (off < 1e-28) break
            for (pp in 0 until p - 1) for (q in pp + 1 until p) {
                if (abs(a[pp][q]) < 1e-300) continue
                val theta = (a[q][q] - a[pp][pp]) / (2.0 * a[pp][q])
                val t = if (theta >= 0) 1.0 / (theta + sqrt(theta * theta + 1.0)) else 1.0 / (theta - sqrt(theta * theta + 1.0))
                val c = 1.0 / sqrt(t * t + 1.0); val s = t * c
                for (k in 0 until p) {
                    val akp = a[k][pp]; val akq = a[k][q]
                    a[k][pp] = c * akp - s * akq; a[k][q] = s * akp + c * akq
                }
                for (k in 0 until p) {
                    val apk = a[pp][k]; val aqk = a[q][k]
                    a[pp][k] = c * apk - s * aqk; a[q][k] = s * apk + c * aqk
                }
            }
        }
        return DoubleArray(p) { i -> a[i][i] }
    }

    fun jacobiEigenVectors(input: Array<DoubleArray>): Array<DoubleArray> {
        val p = input.size
        val a = Array(p) { i -> DoubleArray(p) { j -> input[i][j] } }
        val v = Array(p) { i -> DoubleArray(p) { j -> if (i == j) 1.0 else 0.0 } }
        for (iter in 0 until 300) {
            var off = 0.0
            for (i in 0 until p) for (j in i + 1 until p) off += a[i][j] * a[i][j]
            if (off < 1e-30) break
            for (pp in 0 until p - 1) for (q in pp + 1 until p) {
                if (abs(a[pp][q]) < 1e-300) continue
                val theta = (a[q][q] - a[pp][pp]) / (2.0 * a[pp][q])
                val t = if (theta >= 0) 1.0 / (theta + sqrt(theta * theta + 1.0)) else 1.0 / (theta - sqrt(theta * theta + 1.0))
                val c = 1.0 / sqrt(t * t + 1.0); val s = t * c
                for (k in 0 until p) {
                    val akp = a[k][pp]; val akq = a[k][q]
                    a[k][pp] = c * akp - s * akq; a[k][q] = s * akp + c * akq
                }
                for (k in 0 until p) {
                    val apk = a[pp][k]; val aqk = a[q][k]
                    a[pp][k] = c * apk - s * aqk; a[q][k] = s * apk + c * aqk
                }
                for (k in 0 until p) {
                    val vkp = v[k][pp]; val vkq = v[k][q]
                    v[k][pp] = c * vkp - s * vkq; v[k][q] = s * vkp + c * vkq
                }
            }
        }
        return v
    }

    /** Independent oracle solution: theta_ref from eigenvectors of X^T X, cov_ref = sigma^2 * (X^T X)^-1. */
    fun solveReference(X: Array<DoubleArray>, y: DoubleArray, sigma2: Double): CalibOutcome {
        val n = X.size; val p = X[0].size
        val xtx = Array(p) { i -> DoubleArray(p) { j -> var s = 0.0; for (r in 0 until n) s += X[r][i] * X[r][j]; s } }
        val xty = DoubleArray(p) { j -> var s = 0.0; for (r in 0 until n) s += X[r][j] * y[r]; s }
        val vecs = jacobiEigenVectors(xtx)
        val eig = jacobiEigenvalues(xtx)
        for (e in eig) if (e <= 1e-30 * eig.max()) return CalibOutcome.Reject("RANK_DEFICIENT", "oracle eigen=$e")
        val theta = DoubleArray(p)
        // reference solve: theta = sum_k (v_k^T (X^T y) / lambda_k) v_k
        for (k in 0 until p) {
            var vkTxty = 0.0
            for (j in 0 until p) vkTxty += vecs[j][k] * xty[j]
            for (j in 0 until p) theta[j] += vecs[j][k] * (vkTxty / eig[k])
        }
        val cov = DoubleArray(p * p)
        for (i in 0 until p) for (j in 0 until p) {
            var s = 0.0
            for (k in 0 until p) s += vecs[i][k] * vecs[j][k] / eig[k]
            cov[i * p + j] = sigma2 * s
        }
        var sse = 0.0
        for (r in 0 until n) { var d = 0.0; for (j in 0 until p) d += X[r][j] * theta[j]; sse += (y[r] - d) * (y[r] - d) }
        val cond = eig.max() / eig.min()
        return CalibOutcome.Ok(theta, cov, sse, p, n - p, cond, sigma2, true)
    }

    /** Scaling Xs = X D  =>  theta = D theta_s, Sigma = D Sigma_s D^T (P1.E). */
    fun scaleColumns(X: Array<DoubleArray>, d: DoubleArray): Array<DoubleArray> =
        Array(X.size) { i -> DoubleArray(X[0].size) { j -> X[i][j] * d[j] } }

    fun unscaleTheta(thetaScaled: DoubleArray, d: DoubleArray): DoubleArray =
        DoubleArray(thetaScaled.size) { j -> d[j] * thetaScaled[j] }

    fun unscaleCov(covScaled: DoubleArray, d: DoubleArray): DoubleArray {
        val p = d.size
        return DoubleArray(p * p) { idx ->
            val i = idx / p; val j = idx % p
            d[i] * covScaled[idx] * d[j]
        }
    }

    /** Correlated 48x12 synthetic fixture, seed 527, known sigma = 0.01 (P1.E / R8-D29). */
    data class CorrelatedFixture(val X: Array<DoubleArray>, val y: DoubleArray, val thetaTrue: DoubleArray, val sigma: Double, val sha256: String)

    fun correlatedFixture(rows: Int = 48, seed: Long = 527, sigma: Double = 0.01): CorrelatedFixture {
        val rng = Random(seed)
        val thetaTrue = doubleArrayOf(0.95, -1.20, 0.85, 1.10, -0.90, 0.75, 1.05, 0.60, -1.15, 0.03, -0.02, 0.04)
        val vels = ArrayList<DoubleArray>(rows)
        val noise = DoubleArray(rows * 3)
        for (i in 0 until rows * 3) noise[i] = rng.nextGaussian()
        for (i in 0 until rows) {
            val vx = -2.0 + 4.0 * rng.nextDouble()
            val vy = 0.7 * vx + 0.5 * noise[i * 3]
            val vz = 0.5 * vx - 0.3 * vy + 0.4 * noise[i * 3 + 1]
            vels.add(doubleArrayOf(vx, vy, vz))
        }
        val X = buildDesign(vels)
        val y = DoubleArray(X.size) { i ->
            var s = 0.0; for (j in 0 until 12) s += X[i][j] * thetaTrue[j]
            s + sigma * noise[(i / 3) * 3 + 2]
        }
        val ser = StringBuilder()
        X.forEach { row -> row.forEach { ser.append(it).append(',') }; ser.append(';') }
        y.forEach { ser.append(it).append(';') }
        return CorrelatedFixture(X, y, thetaTrue, sigma, Digest.sha256(ser.toString().toByteArray(Charsets.UTF_8)))
    }
}

/**
 * Fusion adapter (P1.B/C/D): binds the real f, h, Q, R with dt = 0, finite PSD checks and the
 * NIS bound for the ORIGINAL scope only (m = 2, alpha = 0.001). Missing original fusion source
 * remains a typed SOURCE_GAP adapter; no new filter claims.
 */
class FusionAdapter(
    private val f: (DoubleArray) -> DoubleArray,
    private val h: (DoubleArray) -> DoubleArray,
    private val Q: Array<DoubleArray>,
    private val R: Array<DoubleArray>
) {
    data class BindResult(val ok: Boolean, val detail: String)

    fun bind(dt: Double): BindResult {
        if (dt != 0.0) return BindResult(false, "dt!=0 outside original scope")
        for (M in listOf(Q, R)) {
            if (M.size != 3 || M.any { it.size != 3 }) return BindResult(false, "dimension")
            for (row in M) for (v in row) if (!v.isFinite()) return BindResult(false, "nonfinite")
            val eig = Calib.jacobiEigenvalues(M)
            if (eig.any { it < -1e-12 }) return BindResult(false, "not PSD: eig=${eig.joinToString()}")
        }
        return BindResult(true, "f,h,Q,R bound; dt=0; finite PSD")
    }

    /** NIS = nu^T S^-1 nu with S = HPH^T + R substitute; bound chi2(m=2, 1-alpha=0.999) = 13.8155. */
    fun nis(innovation: DoubleArray, S: Array<DoubleArray>): Double {
        val m = innovation.size
        require(S.size == m)
        val inv = invert2or3(S, m)
        var s = 0.0
        for (i in 0 until m) for (j in 0 until m) s += innovation[i] * inv[i * m + j] * innovation[j]
        return s
    }

    fun nisBound(m: Int = 2, alpha: Double = 0.001): Double {
        require(m == 2 && alpha == 0.001) { "outside original bound scope" }
        return 13.815510557964274
    }

    private fun invert2or3(A: Array<DoubleArray>, m: Int): DoubleArray {
        if (m == 2) {
            val det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
            require(det != 0.0)
            return doubleArrayOf(A[1][1] / det, -A[0][1] / det, -A[1][0] / det, A[0][0] / det)
        }
        val a = A[0][0]; val b = A[0][1]; val c = A[0][2]
        val d = A[1][0]; val e = A[1][1]; val ff = A[1][2]
        val g = A[2][0]; val hh = A[2][1]; val i = A[2][2]
        val A2 = e * i - ff * hh; val B2 = -(d * i - ff * g); val C2 = d * hh - e * g
        val det = a * A2 + b * B2 + c * C2
        require(det != 0.0)
        val inv = DoubleArray(9)
        inv[0] = A2 / det
        inv[1] = -(b * i - c * hh) / det
        inv[2] = (b * ff - c * e) / det
        inv[3] = B2 / det
        inv[4] = (a * i - c * g) / det
        inv[5] = -(a * ff - c * d) / det
        inv[6] = C2 / det
        inv[7] = -(a * hh - b * g) / det
        inv[8] = (a * e - b * d) / det
        return inv
    }
}
