package nexus.r8

import java.security.MessageDigest
import java.nio.ByteBuffer
import java.nio.ByteOrder

object Digest {
    fun sha256(s: String): String = sha256(s.toByteArray(Charsets.UTF_8))
    fun sha256(bytes: ByteArray): String {
        val md = MessageDigest.getInstance("SHA-256")
        return md.digest(bytes).joinToString("") { "%02x".format(it) }
    }
    fun sha256(vararg parts: ByteArray): String {
        val md = MessageDigest.getInstance("SHA-256")
        parts.forEach { md.update(it) }
        return md.digest().joinToString("") { "%02x".format(it) }
    }
}

object Hex {
    fun decode(s: String): ByteArray {
        require(s.length % 2 == 0)
        return ByteArray(s.length / 2) { i -> ((Character.digit(s[i * 2], 16) shl 4) + Character.digit(s[i * 2 + 1], 16)).toByte() }
    }
    fun encode(b: ByteArray): String = b.joinToString("") { "%02x".format(it) }
}

/** Deterministic monotone simulation clock (host reference; not a device clock). */
class SimClock(var nowNs: Long = 0L) {
    fun now(): Long = nowNs
    fun advance(deltaNs: Long): Long { require(deltaNs >= 0); nowNs = Math.addExact(nowNs, deltaNs); return nowNs }
}

/**
 * HOST_REFERENCE_CONTRACT (not the original VC29 field spec; original 50-byte BE legacy
 * layout is bound by private custody and stays SOURCE_GAP for exact field semantics).
 *
 * LEGACY50 host fixture layout, 50 bytes, big-endian:
 *   [0..7]   T0  (long ns)
 *   [8..15]  T1  (long ns)
 *   [16..23] T2  (long ns)
 *   [24]     flags (0 = physical, 1 = synthetic; 2..255 invalid)
 *   [25]     stream (0 = acc, 1 = gyro; others invalid)
 *   [26..33] seq (long, > 0)
 *   [34..49] sample payload: 4 x IEEE754 float32 BE, all finite
 */
object Legacy50 {
    const val SIZE = 50
    fun encode(t0: Long, t1: Long, t2: Long, flags: Int, stream: Int, seq: Long, sample: FloatArray): ByteArray {
        require(sample.size == 4)
        val b = ByteArray(SIZE)
        val buf = ByteBuffer.wrap(b).order(ByteOrder.BIG_ENDIAN)
        buf.putLong(t0).putLong(t1).putLong(t2)
        buf.put(flags.toByte())
        buf.put(stream.toByte())
        buf.putLong(seq)
        sample.forEach { buf.putFloat(it) }
        return b
    }
    fun t0(b: ByteArray): Long = ByteBuffer.wrap(b).order(ByteOrder.BIG_ENDIAN).getLong(0)
    fun t1(b: ByteArray): Long = ByteBuffer.wrap(b).order(ByteOrder.BIG_ENDIAN).getLong(8)
    fun t2(b: ByteArray): Long = ByteBuffer.wrap(b).order(ByteOrder.BIG_ENDIAN).getLong(16)
    fun flags(b: ByteArray): Int = b[24].toInt() and 0xFF
    fun stream(b: ByteArray): Int = b[25].toInt() and 0xFF
    fun seq(b: ByteArray): Long = ByteBuffer.wrap(b).order(ByteOrder.BIG_ENDIAN).getLong(26)
    fun sample(b: ByteArray): FloatArray {
        val buf = ByteBuffer.wrap(b).order(ByteOrder.BIG_ENDIAN)
        return FloatArray(4) { buf.getFloat(34 + 4 * it) }
    }
    fun sampleFinite(b: ByteArray): Boolean = sample(b).all { java.lang.Float.isFinite(it) }
}

/** Immutable record identity I = (device, boot, session, generation, stream, seq). */
data class RecordIdentity(
    val device: String, val boot: String, val session: String,
    val generation: Long, val stream: Int, val seq: Long
) {
    fun scopeKey(): String = Digest.sha256(
        "$device\u0000$boot\u0000$session\u0000$generation".toByteArray(Charsets.UTF_8)
    )
}

/** Sort key K = (T0, stream, seq), canonical ordering key. */
data class SortKey(val t0: Long, val stream: Int, val seq: Long) : Comparable<SortKey> {
    override fun compareTo(other: SortKey): Int {
        t0.compareTo(other.t0).let { if (it != 0) return it }
        stream.compareTo(other.stream).let { if (it != 0) return it }
        return seq.compareTo(other.seq)
    }
}

enum class SyntaxValidity { VALID, INVALID_TIME_ORDER, INVALID_SEQ, INVALID_FLAGS, INVALID_STREAM, NONFINITE_SAMPLE, WRONG_SIZE }

object RecordSyntax {
    /** Full scope+syntax validation of a 50-byte legacy record against an identity. */
    fun validate(bytes: ByteArray, id: RecordIdentity): SyntaxValidity {
        if (bytes.size != Legacy50.SIZE) return SyntaxValidity.WRONG_SIZE
        val t0 = Legacy50.t0(bytes); val t1 = Legacy50.t1(bytes); val t2 = Legacy50.t2(bytes)
        if (t0 < 0 || t0 > t1 || t1 > t2) return SyntaxValidity.INVALID_TIME_ORDER
        val seq = Legacy50.seq(bytes)
        if (seq <= 0) return SyntaxValidity.INVALID_SEQ
        if (seq == Long.MAX_VALUE) return SyntaxValidity.INVALID_SEQ
        val f = Legacy50.flags(bytes)
        if (f !in 0..1) return SyntaxValidity.INVALID_FLAGS
        val s = Legacy50.stream(bytes)
        if (s !in 0..1) return SyntaxValidity.INVALID_STREAM
        if (s != id.stream || seq != id.seq) return SyntaxValidity.INVALID_STREAM
        if (!Legacy50.sampleFinite(bytes)) return SyntaxValidity.NONFINITE_SAMPLE
        return SyntaxValidity.VALID
    }
}

/** Owned immutable record bytes bound to identity, digest over the full byte content. */
class OwnedRecord(val identity: RecordIdentity, val bytes: ByteArray) {
    val digest: String = Digest.sha256(bytes)
    val key: SortKey = SortKey(Legacy50.t0(bytes), identity.stream, identity.seq)
    init { bytes.clone() } // defensive: owned copy; no aliasing of caller buffers
}
