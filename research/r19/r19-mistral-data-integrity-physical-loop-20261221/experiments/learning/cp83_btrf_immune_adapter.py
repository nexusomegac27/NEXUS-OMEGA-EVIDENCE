"""C1 metadata-only reference; no execution, patching, signatures or authority."""
from dataclasses import dataclass
from fractions import Fraction
import unittest

@dataclass(frozen=True)
class Case:
    symptom: str
    witness: str  # receipt-only or independently verified; not authenticated by this module
    new_session: bool
    historic_data_preserved: bool
    product_cause_proven: bool
    harness_cause_proven: bool
    invariant_breach_proven: bool

def triage(c: Case):
    # A missing witness is neither a success nor evidence of harm.
    if c.witness not in {"RECEIPT_ONLY", "INDEPENDENTLY_VERIFIED"}:
        return "OBSERVE_ONLY"
    if c.invariant_breach_proven:
        return "PRESERVE_ISOLATE_INVESTIGATE"
    if (c.product_cause_proven or c.harness_cause_proven) and c.witness != "INDEPENDENTLY_VERIFIED":
        return "DISCRIMINATE_CAUSES"
    if c.product_cause_proven and c.harness_cause_proven:
        return "DISCRIMINATE_CAUSES"
    if c.harness_cause_proven:
        return "REPAIR_TEST_ONLY_RECOMMENDED"
    if c.product_cause_proven:
        return "PROPOSE_SCOPED_PATCH"
    if c.symptom == "START_PAIR_TIMEOUT" and not c.new_session and c.historic_data_preserved:
        return "DIAGNOSE_START_PATH"
    if c.symptom == "RESIDENT_IDLE_PID" and c.historic_data_preserved:
        return "OBSERVE_NO_APP_PATCH"
    return "DISCRIMINATE_CAUSES"

def priority(*, context, prior_context, now, recorded, horizon):
    """Illustrative linear time priority; immutable evidence retained; NO gate use."""
    if any(type(x) is not int for x in (now, recorded, horizon)) or horizon <= 0 or recorded < 0 or now < recorded:
        raise ValueError("invalid monotonic age or horizon")
    if context != prior_context:
        return Fraction(0)
    return Fraction(max(0, horizon-(now-recorded)), horizon)

def review_candidate(*, distinct_candidate, matched_input, fail_before,
                     pass_after, heldout_pass, invariants_pass, retention_pass,
                     rollback_proven, independently_reverified, scope_bound):
    """Caller-supplied predicates to be verified externally, no admission authority."""
    flags=(distinct_candidate,matched_input,fail_before,pass_after,heldout_pass,
           invariants_pass,retention_pass,rollback_proven,independently_reverified,scope_bound)
    if any(type(v) is not bool for v in flags):
        raise ValueError("explicit Boolean evidence predicates required")
    return "ELIGIBLE_FOR_INDEPENDENT_REVIEW_ONLY" if all(flags) else "EVIDENCE_INCOMPLETE_OR_FAILED"

class Test(unittest.TestCase):
    def setUp(self):
        self.c=Case("START_PAIR_TIMEOUT","RECEIPT_ONLY",False,True,False,False,False)
        self.good={x:True for x in ("distinct_candidate","matched_input","fail_before","pass_after",
          "heldout_pass","invariants_pass","retention_pass","rollback_proven","independently_reverified","scope_bound")}
    def test_cp82_case(self): self.assertEqual(triage(self.c),"DIAGNOSE_START_PATH")
    def test_missing(self): self.assertEqual(triage(Case("START_PAIR_TIMEOUT","UNKNOWN",False,True,False,False,False)),"OBSERVE_ONLY")
    def test_harness(self): self.assertEqual(triage(Case("START_PAIR_TIMEOUT","INDEPENDENTLY_VERIFIED",False,True,False,True,False)),"REPAIR_TEST_ONLY_RECOMMENDED")
    def test_product(self): self.assertEqual(triage(Case("START_PAIR_TIMEOUT","INDEPENDENTLY_VERIFIED",False,True,True,False,False)),"PROPOSE_SCOPED_PATCH")
    def test_breach_dominates(self): self.assertEqual(triage(Case("ANY","INDEPENDENTLY_VERIFIED",False,False,True,True,True)),"PRESERVE_ISOLATE_INVESTIGATE")
    def test_receipt_not_root_cause(self): self.assertEqual(triage(Case("ANY","RECEIPT_ONLY",True,True,True,False,False)),"DISCRIMINATE_CAUSES")
    def test_conflict(self): self.assertEqual(triage(Case("ANY","INDEPENDENTLY_VERIFIED",True,True,True,True,False)),"DISCRIMINATE_CAUSES")
    def test_resident_idle(self): self.assertEqual(triage(Case("RESIDENT_IDLE_PID","RECEIPT_ONLY",False,True,False,False,False)),"OBSERVE_NO_APP_PATCH")
    def test_decay(self): self.assertEqual([priority(context="x",prior_context="x",now=n,recorded=0,horizon=10) for n in (0,5,10,20)], [1,Fraction(1,2),0,0])
    def test_context_drift(self): self.assertEqual(priority(context="new",prior_context="old",now=0,recorded=0,horizon=10),0)
    def test_time_regress(self):
        with self.assertRaises(ValueError):priority(context="x",prior_context="x",now=0,recorded=1,horizon=10)
    def test_review_only(self): self.assertEqual(review_candidate(**self.good),"ELIGIBLE_FOR_INDEPENDENT_REVIEW_ONLY")
    def test_every_missing_predicate(self):
        for k in self.good:
            with self.subTest(k=k): self.assertEqual(review_candidate(**{**self.good,k:False}),"EVIDENCE_INCOMPLETE_OR_FAILED")
    def test_wrong_type(self):
        with self.assertRaises(ValueError):review_candidate(**{**self.good,"heldout_pass":"PASS"})

if __name__=="__main__":
    unittest.main()
