#!/usr/bin/env python3
import json
import tempfile
import unittest
from pathlib import Path

from scripts import nexus_omega_seal as S


class OmegaSealTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
        self.subject = self.root / "00_NEXUS_OMEGA_ORDER.md"
        self.subject.write_text("# NEXUS Ω — ORDER\n", encoding="utf-8")
        self.parent = self.root / "PARENT.md"
        self.parent.write_text("parent\n", encoding="utf-8")

    def tearDown(self): self.tmp.cleanup()

    def make(self):
        return S.create(self.subject, document_class="ORDER",
                        object_id="NEXUS_OMEGA_R15_ORDER_20261220_R1",
                        lineage_id="NEXUS_OMEGA_R15_ORDER_LINEAGE",
                        revision="R1", sequence=0, producer="AXIOM",
                        parent_object_id="NEXUS_OMEGA_R15_ORDER_20261220_R0",
                        parent_sha256=S.sha256(self.parent.read_bytes()),
                        recorded_at="2026-12-20T10:00:00Z")

    def test_create_and_verify_exact_bytes(self):
        seal = self.make()
        self.assertEqual(S.verify(seal, self.subject, self.parent), [])
        self.assertEqual(len(seal["seal_sha256"]), 64)
        self.assertIn("NEXUS Ω — ORDER", S.markdown(seal))

    def test_subject_mutation_fails(self):
        seal = self.make(); self.subject.write_text("mutated\n", encoding="utf-8")
        errors = S.verify(seal, self.subject, self.parent)
        self.assertIn("SUBJECT_BYTES", errors)
        self.assertIn("SUBJECT_SHA256", errors)

    def test_seal_mutation_fails(self):
        seal = self.make(); seal["producer"] = "OTHER"
        self.assertIn("SEAL_SHA256", S.verify(seal, self.subject, self.parent))

    def test_parent_bytes_are_required_and_rehashed(self):
        seal = self.make()
        self.assertIn("PARENT_SUBJECT_NOT_SUPPLIED", S.verify(seal, self.subject))
        self.parent.write_text("mutated parent\n", encoding="utf-8")
        self.assertIn("PARENT_SHA256", S.verify(seal, self.subject, self.parent))

    def test_invalid_producer_and_time_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "PRODUCER"):
            S.create(self.subject, document_class="ORDER", object_id="NEXUS_OMEGA_R15_ORDER_20261220_R1", lineage_id="NEXUS_OMEGA_R15_ORDER_LINEAGE", revision="R1", sequence=0, producer="", parent_object_id="NEXUS_OMEGA_PARENT", parent_sha256=None)
        with self.assertRaisesRegex(ValueError, "RECORDED_AT_UTC"):
            S.create(self.subject, document_class="ORDER", object_id="NEXUS_OMEGA_R15_ORDER_20261220_R1", lineage_id="NEXUS_OMEGA_R15_ORDER_LINEAGE", revision="R1", sequence=0, producer="AXIOM", parent_object_id="NEXUS_OMEGA_PARENT", parent_sha256=None, recorded_at="not-a-time")

    def test_digest_shape_is_enforced(self):
        with self.assertRaisesRegex(ValueError, "PARENT_SHA256"):
            S.create(self.subject, document_class="ORDER",
                     object_id="NEXUS_OMEGA_R15_ORDER_20261220_R1",
                     lineage_id="NEXUS_OMEGA_R15_ORDER_LINEAGE",
                     revision="R1", sequence=0, producer="AXIOM",
                     parent_object_id="NEXUS_OMEGA_PARENT", parent_sha256="abc")

    def test_duplicate_keys_rejected_by_cli_loader(self):
        with self.assertRaisesRegex(ValueError, "DUPLICATE_JSON_KEY"):
            json.loads('{"a":1,"a":2}', object_pairs_hook=S.strict_object)


if __name__ == "__main__": unittest.main()
