import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from wake import wake, digest, ROLES


class WakeTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        refs = {}
        for label in ("charter", "order", "adjudication", "index"):
            data = label.encode()
            (self.root / label).write_bytes(data)
            refs[label] = dict(path=label, sha256=digest(data), bytes=len(data))
        self.manifest = dict(schema="nexus.wake.irp.v0.1", project="NEXUS_OMEGA",
            checkpoint="CP50/R7", parent="a"*40, claim="C1_DESCRIPTIVE_ONLY",
            refs=refs, roles={r:r for r in ROLES}, lessons=["test"],
            status={"physical":"NOT_AUTHORIZED"})
        self.pin()

    def pin(self):
        data = json.dumps(self.manifest).encode()
        (self.root/"manifest.json").write_bytes(data)
        self.sha = digest(data)

    def call(self, role="MISTRAL"):
        return wake(self.root, "manifest.json", self.sha, role)

    def test_role_and_no_privilege(self):
        for r in ROLES:
            result = self.call(r)
            self.assertEqual(result["requested_role"], r)
            self.assertFalse(result["identity_authenticated"])
            self.assertEqual(result["authority"], "NONE_FROM_WAKE")

    def test_repeat_and_no_writes(self):
        prior = {p.name:p.read_bytes() for p in self.root.iterdir()}
        self.assertEqual(self.call(), self.call())
        self.assertEqual(prior, {p.name:p.read_bytes() for p in self.root.iterdir()})

    def test_bad_role(self):
        with self.assertRaisesRegex(ValueError, "UNKNOWN_ROLE"): self.call("ADMIN")

    def test_wrong_pin(self):
        self.sha = "f"*64
        with self.assertRaisesRegex(ValueError, "MANIFEST_MISMATCH"): self.call()

    def test_no_pin(self):
        self.sha = ""
        with self.assertRaisesRegex(ValueError, "PIN_REQUIRED"): self.call()

    def test_tampered_reference(self):
        (self.root/"order").write_text("other")
        with self.assertRaisesRegex(ValueError, "REFERENCE_MISMATCH"): self.call()

    def test_missing_reference(self):
        (self.root/"order").unlink()
        with self.assertRaisesRegex(ValueError, "ARTIFACT_MISSING"): self.call()

    def test_traversal(self):
        self.manifest["refs"]["order"]["path"] = "../order"
        self.pin()
        with self.assertRaisesRegex(ValueError, "INVALID_PATH"): self.call()

    def test_symlink(self):
        (self.root/"order").unlink()
        try:
            (self.root/"order").symlink_to(self.root/"charter")
        except OSError as exc:
            if getattr(exc, "winerror", None) == 1314:
                self.skipTest("OS symlink creation privilege unavailable (WinError 1314); real-link test NOT_RUN")
            raise
        with self.assertRaisesRegex(ValueError, "SYMLINK_REFUSED"): self.call()

    def test_symlink_check_mocked(self):
        original = Path.is_symlink
        def mocked(path):
            return path == self.root / "order" or original(path)
        with patch.object(Path, "is_symlink", mocked):
            with self.assertRaisesRegex(ValueError, "SYMLINK_REFUSED"): self.call()

    def test_duplicate_json(self):
        data = (self.root/"manifest.json").read_bytes()
        data = data[:-1] + b', "schema":"nexus.wake.irp.v0.1"}'
        (self.root/"manifest.json").write_bytes(data)
        self.sha = digest(data)
        with self.assertRaisesRegex(ValueError, "DUPLICATE_JSON_KEY"): self.call()

    def test_bad_reference_set(self):
        del self.manifest["refs"]["order"]
        self.pin()
        with self.assertRaisesRegex(ValueError, "REFERENCE_SET"): self.call()

    def test_physical_promotion(self):
        self.manifest["status"]["physical"] = "AUTHORIZED"
        self.pin()
        with self.assertRaisesRegex(ValueError, "STATUS_INVALID"): self.call()

    def test_bounded_lessons(self):
        self.manifest["lessons"] = ["x"]*5
        self.pin()
        with self.assertRaisesRegex(ValueError, "LESSONS_INVALID"): self.call()


if __name__ == "__main__":
    unittest.main()
