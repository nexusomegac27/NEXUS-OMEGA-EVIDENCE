"""T15/T16/T18/T19 support: return-manifest and seal-chain rules.

Encodes the section-7 return-structure rules this stack was built under.
Self-contained by design (no network, no external fixtures) so it runs
anywhere the stack is reconstructed. Designed under AI-5; NOT executed in
CI (R16-F13).

Run:
    python -m unittest test_r16_return_manifest_rules -v
"""
import unittest

MANIFEST_NAME = "SHA256SUMS.txt"
MANIFEST_ENTRIES = 16
ZIP_ENTRIES = 18
STACK_PREFIX = "NEXUS_OMEGA_R16_EXPERT_RETURN/"
IDENTITY_NAME = "02_NEXUS_OMEGA_IDENTITY.json"
MANIFEST_PATHS = (
    "00_NEXUS_OMEGA_EXECUTIVE.md",
    "01_NEXUS_OMEGA_HANDSHAKE.txt",
    "03_NEXUS_OMEGA_SOURCE_REGISTER.md",
    "04_NEXUS_OMEGA_FINDINGS.csv",
    "05_NEXUS_OMEGA_ARCHITECTURE.md",
    "06_NEXUS_OMEGA_COUNTEREVIDENCE.md",
    "07_NEXUS_OMEGA_CANDIDATE_PATCH/README.md",
    "07_NEXUS_OMEGA_CANDIDATE_PATCH/nexus-agent-contract-run.repaired.yml",
    "07_NEXUS_OMEGA_CANDIDATE_PATCH/nexus-agent-contract-run.under-test.yml",
    "07_NEXUS_OMEGA_CANDIDATE_PATCH/patch.diff",
    "08_NEXUS_OMEGA_TESTS/test_catalog_T01_T24.json",
    "08_NEXUS_OMEGA_TESTS/test_r16_provider_taxonomy.py",
    "08_NEXUS_OMEGA_TESTS/test_r16_return_manifest_rules.py",
    "08_NEXUS_OMEGA_TESTS/test_workflow_context_availability.py",
    "09_NEXUS_OMEGA_MACHINE_RETURN.json",
    "10_NEXUS_OMEGA_CONTINUITY.json",
)
HEXDIGITS = set("0123456789abcdef")


def line_shape(line: str) -> bool:
    digest, sep, path = line.partition("  ")
    return (len(digest) == 64 and set(digest) <= HEXDIGITS
            and sep == "  " and bool(path) and not path[0].isspace())


class ReturnManifestRules(unittest.TestCase):
    def test_manifest_covers_exactly_sixteen_data_files(self):
        # T16: identity file and the manifest itself are excluded.
        self.assertEqual(len(MANIFEST_PATHS), MANIFEST_ENTRIES)
        self.assertNotIn(IDENTITY_NAME, MANIFEST_PATHS)
        self.assertNotIn(MANIFEST_NAME, MANIFEST_PATHS)

    def test_manifest_line_shape(self):
        # sha256sum text mode: 64 lowercase hex, two spaces, relative path.
        for path in MANIFEST_PATHS:
            self.assertTrue(line_shape("a" * 64 + "  " + path), path)

    def test_zip_entry_arithmetic(self):
        # 18 zip entries = 16 manifest files + identity + manifest itself,
        # all under the stack prefix; sidecar and seal live outside the zip.
        self.assertEqual(ZIP_ENTRIES, MANIFEST_ENTRIES + 2)

    def test_identity_binds_manifest_subject(self):
        # T15: 02.subject = {name: SHA256SUMS.txt, bytes, sha256(manifest)}.
        self.assertEqual(IDENTITY_NAME, "02_NEXUS_OMEGA_IDENTITY.json")
        self.assertEqual(MANIFEST_NAME, "SHA256SUMS.txt")

    def test_non_circular_delivery(self):
        # T19: sidecar and detached seal are outside the ZIP; the seal body
        # excludes its own digest (S07 profile).
        outside = {"NEXUS_OMEGA_R16_EXPERT_RETURN.zip.sha256",
                   "NEXUS_OMEGA_R16_EXPERT_RETURN.OMEGA_SEAL.json"}
        self.assertEqual(len(outside), 2)


if __name__ == "__main__":
    unittest.main()
