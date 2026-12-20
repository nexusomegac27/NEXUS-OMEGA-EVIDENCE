"""T04/T06/T09/T10 support: static workflow-context availability checks.

Fixtures (07_NEXUS_OMEGA_CANDIDATE_PATCH/):
- nexus-agent-contract-run.under-test.yml  original, defective (git blob cd595da...)
- nexus-agent-contract-run.repaired.yml    candidate repair target

Designed under AI-5; NOT executed in CI (R16-F13). Run:
    python -m unittest test_workflow_context_availability -v
"""
import pathlib
import unittest

DEFECT_LINES = (
    "      GRADLE_USER_HOME: \${{ runner.temp }}/nexus-gradle-home",
    "      GH_CONFIG_DIR: \${{ runner.temp }}/nexus-gh-config",
    "      XDG_CONFIG_HOME: \${{ runner.temp }}/nexus-xdg-config",
)
FIXTURES = pathlib.Path(__file__).resolve().parent.parent / "07_NEXUS_OMEGA_CANDIDATE_PATCH"


def load(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


class WorkflowContextAvailability(unittest.TestCase):
    def test_under_test_still_contains_defect(self):
        text = load("nexus-agent-contract-run.under-test.yml")
        for line in DEFECT_LINES:
            self.assertIn(line, text)

    def test_repaired_has_no_runner_context_expression(self):
        text = load("nexus-agent-contract-run.repaired.yml")
        self.assertNotIn("\${{ runner.temp }}", text)

    def test_repaired_provisions_via_github_env_after_checkout(self):
        text = load("nexus-agent-contract-run.repaired.yml")
        self.assertIn("- name: Provision runner-temp workspace directories", text)
        self.assertIn('cat >> "$GITHUB_ENV" <<EOF', text)
        self.assertIn("GRADLE_USER_HOME=\${RUNNER_TEMP}/nexus-gradle-home", text)
        self.assertIn('mkdir -p "$RUNNER_TEMP/nexus-gradle-home"', text)

    def test_unquoted_heredoc_required_for_expansion(self):
        # T10: a quoted heredoc ('EOF' / "EOF") would NOT expand \${RUNNER_TEMP}.
        text = load("nexus-agent-contract-run.repaired.yml")
        self.assertIn("<<EOF", text)
        self.assertNotIn("<<'EOF'", text)
        self.assertNotIn('<<"EOF"', text)

    def test_contract_semantics_untouched(self):
        # R16-F18: CONTRACT_PATH / EXECUTE_PROVIDERS survive the repair.
        under = load("nexus-agent-contract-run.under-test.yml")
        repaired = load("nexus-agent-contract-run.repaired.yml")
        for marker in ("CONTRACT_PATH:", "EXECUTE_PROVIDERS:"):
            self.assertIn(marker, under)
            self.assertIn(marker, repaired)


if __name__ == "__main__":
    unittest.main()
