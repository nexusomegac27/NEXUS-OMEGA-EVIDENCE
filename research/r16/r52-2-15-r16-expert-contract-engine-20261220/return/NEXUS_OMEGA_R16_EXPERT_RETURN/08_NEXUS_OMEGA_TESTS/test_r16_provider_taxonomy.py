"""T12/T13 support: rule-mirror of the S04-bound provider error taxonomy.

Source of truth: scripts/nexus_agent_contract.py:classify_provider_error
(26,145 B source read at main b425125, register entry S04). This fixture
re-implements the documented rules locally because the engine source is not
part of this return; it validates the pre-registered catalog expectations,
not the engine itself (R16-F05, R16-F13).

HTTP status codes are extracted by digit-run tokenization (split on non-digit
runs): a token counts only if it is exactly three digits long and starts with
4 or 5. This approximates word boundaries; a three-digit code embedded in a
longer digit run is deliberately not counted.

Run:
    python -m unittest test_r16_provider_taxonomy -v
"""
import re
import unittest

TRANSIENT_HTTP = {"429", "500", "502", "503", "504"}


def _status_codes(upper: str):
    return {tok for tok in re.split(r"[^0-9]+", upper)
            if len(tok) == 3 and tok[0] in "45"}


def classify(text: str):
    upper = text.upper()
    if _status_codes(upper) & TRANSIENT_HTTP or "UNAVAILABLE" in upper or "NO CAPACITY" in upper:
        return "RETRY_TRANSIENT_PROVIDER_CAPACITY", True
    if "ACCESSDENIED" in upper or "ACCESS IS DENIED" in upper or "PERMISSION DENIED" in upper:
        return "BLOCKED_EXECUTION_ENVIRONMENT", False
    return "BLOCKED_PROVIDER_NONTRANSIENT", False


class ProviderTaxonomy(unittest.TestCase):
    def test_transient_http_statuses_retry(self):
        for status in sorted(TRANSIENT_HTTP):
            label, retry = classify("HTTP " + status)
            self.assertEqual(label, "RETRY_TRANSIENT_PROVIDER_CAPACITY")
            self.assertTrue(retry)

    def test_capacity_phrases_retry(self):
        for phrase in ("service UNAVAILABLE", "provider at NO CAPACITY"):
            label, retry = classify(phrase)
            self.assertEqual(label, "RETRY_TRANSIENT_PROVIDER_CAPACITY")
            self.assertTrue(retry)

    def test_environment_block_no_retry(self):
        for phrase in ("AccessDenied", "Access is denied", "PERMISSION DENIED"):
            label, retry = classify(phrase)
            self.assertEqual(label, "BLOCKED_EXECUTION_ENVIRONMENT")
            self.assertFalse(retry)

    def test_rest_is_nontransient_no_retry(self):
        label, retry = classify("invalid request: unknown contract")
        self.assertEqual(label, "BLOCKED_PROVIDER_NONTRANSIENT")
        self.assertFalse(retry)

    def test_status_embedded_in_longer_digit_run_not_counted(self):
        label, retry = classify("request 14295 bytes oversized")
        self.assertEqual(label, "BLOCKED_PROVIDER_NONTRANSIENT")
        self.assertFalse(retry)


if __name__ == "__main__":
    unittest.main()
