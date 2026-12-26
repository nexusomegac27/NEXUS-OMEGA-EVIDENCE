import copy
import unittest
from benchmark import compare, describe, QUALITY, COST, COUNTS

def row():
    return dict(episode="a", workload="w", oracle="o", environment="e",
                variant="baseline", evidence_ref="receipt", mode="PROSPECTIVE",
                quality={k:"PASS" for k in QUALITY}, cost={k:10 for k in COST},
                counts=dict(attempts=3, valid_attempts=1, invalid_attempts=2,
                            aborted_attempts=0, avoidable_repetitions=None))

class Tests(unittest.TestCase):
    def pair(self):
        a=row(); b=copy.deepcopy(a); b.update(episode="b",variant="new"); return a,b

    def test_gain(self):
        a,b=self.pair();b["cost"]["tokens"]=1
        self.assertEqual(compare(a,b)["state"],"PAIR_OBSERVED_PARETO_GAIN")

    def test_regression(self):
        a,b=self.pair();b["quality"]["oracle_validity"]="FAIL";b["cost"]["tokens"]=1
        self.assertEqual(compare(a,b)["state"],"QUALITY_NOT_ESTABLISHED")

    def test_unknown_cost(self):
        a,b=self.pair();b["cost"]["tokens"]=None
        self.assertEqual(compare(a,b)["state"],"INSUFFICIENT_COST_COVERAGE")

    def test_unmatched(self):
        a,b=self.pair();b["environment"]="different"
        self.assertEqual(compare(a,b)["state"],"UNMATCHED")

    def test_retrospective(self):
        a,b=self.pair();a["mode"]="RETROSPECTIVE";b["cost"]["tokens"]=1
        self.assertEqual(compare(a,b)["state"],"DESCRIPTIVE_ONLY")

    def test_tradeoff(self):
        a,b=self.pair();b["cost"]["tokens"]=1;b["cost"]["active_ms"]=11
        self.assertEqual(compare(a,b)["state"],"NO_PARETO_GAIN_OR_TRADEOFF")

    def test_invalid_fraction(self):
        self.assertEqual(describe(row())["invalid_fraction"],2/3)

    def test_duplicate(self):
        a,b=self.pair();b["episode"]="a"
        with self.assertRaises(ValueError): compare(a,b)

    def test_counts(self):
        a=row();a["counts"]["attempts"]=4
        with self.assertRaises(ValueError): describe(a)

    def test_unknown_quality(self):
        a,b=self.pair();b["quality"]["result_accuracy"]="UNKNOWN"
        self.assertEqual(compare(a,b)["state"],"QUALITY_NOT_ESTABLISHED")
