# -*- coding: utf-8 -*-
"""Unit tests: Atomic Timestamp Generator — tuple atomicity (M2), causal
chaining (M3), signature verification (M4), determinism."""
import unittest

from _support import GENESIS_KEY, tamper_timestamp

from chrono_anchor.atomic_clock import (
    GENESIS_HASH,
    AtomicClock,
    AtomicClockError,
    ScriptedTimeSource,
    Timestamp,
    chain_input,
)


def make_clock(mono=1_000_000_000, wall=1700000100000, key=GENESIS_KEY,
               uncertainty=0):
    return AtomicClock(key, ScriptedTimeSource(mono, wall, uncertainty))


class TestTupleAtomicityM2(unittest.TestCase):
    def test_stamp_is_single_namedtuple_with_spec_prefix(self):
        ts = make_clock().stamp("UNIT:A")
        self.assertIsInstance(ts, Timestamp)
        self.assertIsInstance(ts, tuple)
        self.assertEqual(
            ts._fields[:4], ("monotonic_ns", "wall_clock_ms", "chain_hash", "signature"))
        self.assertEqual(ts._fields[4:], ("prev_chain_hash", "label"))

    def test_timestamp_is_immutable(self):
        ts = make_clock().stamp("UNIT:A")
        with self.assertRaises(AttributeError):
            ts.monotonic_ns = 0

    def test_invalid_labels_and_sources_fail_closed(self):
        clock = make_clock()
        for label in ("", "   ", None, 42):
            with self.subTest(label=label):
                with self.assertRaises(AtomicClockError):
                    clock.stamp(label)


class TestCausalChainingM3(unittest.TestCase):
    def test_first_stamp_anchors_at_genesis(self):
        ts = make_clock().stamp("UNIT:A")
        self.assertEqual(ts.prev_chain_hash, GENESIS_HASH)

    def test_chain_linkage_over_twenty_stamps(self):
        clock = make_clock()
        stamps = [clock.stamp("UNIT:%02d" % i) for i in range(20)]
        self.assertEqual(stamps[0].prev_chain_hash, GENESIS_HASH)
        for prev, cur in zip(stamps, stamps[1:]):
            self.assertEqual(cur.prev_chain_hash, prev.chain_hash)
        self.assertTrue(clock.verify_chain())
        self.assertEqual(clock.last_chain_hash, stamps[-1].chain_hash)

    def test_broken_sequence_is_detected(self):
        clock = make_clock()
        first, second, third = (clock.stamp("UNIT:%d" % i) for i in range(3))
        self.assertFalse(clock.verify_chain([first, third]))
        self.assertFalse(clock.verify_chain([second]))  # prev != origin


class TestSignatureVerificationM4(unittest.TestCase):
    def test_valid_stamp_verifies(self):
        clock = make_clock()
        self.assertEqual(clock.verify_ts(clock.stamp("UNIT:A")), "VALID")

    def test_every_tampered_field_is_invalid(self):
        clock = make_clock()
        ts = clock.stamp("UNIT:A")
        mutants = [
            ("monotonic_ns", tamper_timestamp(ts, "monotonic_ns", ts.monotonic_ns + 1)),
            ("wall_clock_ms", tamper_timestamp(ts, "wall_clock_ms", ts.wall_clock_ms + 1)),
            ("chain_hash", tamper_timestamp(ts, "chain_hash", "0" * 64)),
            ("signature", tamper_timestamp(ts, "signature", "0" * 64)),
            ("prev_chain_hash", tamper_timestamp(ts, "prev_chain_hash", "0" * 64)),
            ("label", tamper_timestamp(ts, "label", "UNIT:B")),
        ]
        for field, mutant in mutants:
            with self.subTest(field=field):
                self.assertEqual(clock.verify_ts(mutant), "INVALID")

    def test_wrong_genesis_key_is_invalid(self):
        ts = make_clock().stamp("UNIT:A")
        other = make_clock(key=b"other-key-000000001")
        self.assertEqual(other.verify_ts(ts), "INVALID")

    def test_missing_signature_is_invalid(self):
        ts = make_clock().stamp("UNIT:A")
        self.assertEqual(clock_verify_blank_signature(ts), "INVALID")

    def test_verify_never_raises_on_garbage(self):
        clock = make_clock()
        for garbage in (None, {}, {"chain_hash": "x"}, "text", 42,
                        ("a", "b", "c", "d")):
            with self.subTest(garbage=garbage):
                self.assertEqual(clock.verify_ts(garbage), "INVALID")

    def test_self_parent_chain_is_invalid(self):
        clock = make_clock()
        ts = clock.stamp("UNIT:A")
        self.assertEqual(
            clock.verify_ts(tamper_timestamp(ts, "prev_chain_hash", ts.chain_hash)),
            "INVALID")


def clock_verify_blank_signature(ts):
    blank = tamper_timestamp(ts, "signature", "")
    return make_clock().verify_ts(blank)


class TestDeterminism(unittest.TestCase):
    def test_identical_inputs_produce_identical_stamps(self):
        first = make_clock().stamp("UNIT:A")
        second = make_clock().stamp("UNIT:A")
        self.assertEqual(first, second)
        self.assertEqual(chain_input(GENESIS_HASH, 1, 2, "x"),
                         chain_input(GENESIS_HASH, 1, 2, "x"))

    def test_ten_repeats_are_byte_identical(self):
        outputs = set()
        for _ in range(10):
            clock = make_clock()
            stamps = [clock.stamp("UNIT:%d" % i) for i in range(5)]
            outputs.add(repr(tuple(stamps)))
        self.assertEqual(len(outputs), 1)


class TestMonotonicGuard(unittest.TestCase):
    def test_monotonic_regression_is_refused(self):
        source = ScriptedTimeSource(monotonic_ns=10, wall_clock_ms=100)
        clock = AtomicClock(GENESIS_KEY, source)
        clock.stamp("UNIT:A")
        with self.assertRaises(AtomicClockError):
            source.set(monotonic_ns=9)
        source.set(wall_clock_ms=50)  # wall may move in a scripted scenario
        self.assertEqual(source.wall_clock_ms(), 50)

    def test_equal_monotonic_is_allowed(self):
        source = ScriptedTimeSource(monotonic_ns=10, wall_clock_ms=100)
        clock = AtomicClock(GENESIS_KEY, source)
        first = clock.stamp("UNIT:A")
        second = clock.stamp("UNIT:B")
        self.assertEqual(first.monotonic_ns, second.monotonic_ns)
        self.assertNotEqual(first.chain_hash, second.chain_hash)
        # Same inputs and same label -> identical hash (determinism).
        replay = ScriptedTimeSource(monotonic_ns=10, wall_clock_ms=100)
        replay_clock = AtomicClock(GENESIS_KEY, replay)
        self.assertEqual(replay_clock.stamp("UNIT:A"), first)


class TestScriptedSource(unittest.TestCase):
    def test_invalid_constructor_values_fail_closed(self):
        for kwargs in (dict(monotonic_ns=-1), dict(wall_clock_ms=-5),
                       dict(uncertainty_ms=-1), dict(monotonic_ns=True),
                       dict(wall_clock_ms=1.5)):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(AtomicClockError):
                    ScriptedTimeSource(**kwargs)

    def test_set_validates_and_advances(self):
        source = ScriptedTimeSource()
        source.advance(wall_ms=100, mono_ns=5)
        self.assertEqual((source.wall_clock_ms(), source.monotonic_ns()), (100, 5))
        with self.assertRaises(AtomicClockError):
            source.set(uncertainty_ms=-1)
        with self.assertRaises(AtomicClockError):
            source.set(wall_clock_ms=-1)


if __name__ == "__main__":
    unittest.main()
