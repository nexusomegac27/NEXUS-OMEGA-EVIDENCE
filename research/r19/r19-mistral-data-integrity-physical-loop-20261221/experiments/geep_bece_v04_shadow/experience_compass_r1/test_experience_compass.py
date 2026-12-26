import copy
import unittest
from experience_compass import replay, summarize, digest, unique_pairs

def episode(i, outcome="GAIN", node="n1", mode="PROSPECTIVE",
            context="queue-v1", candidate="vc61", elapsed=1000, terminal="FAIL"):
    p = dict(schema=1, kind="PLAN", episode=f"e{i}", unit=f"u{i}", node=node,
             context=context, candidate=candidate, strategy="trace", question="why?",
             falsifier="fixed observation", oracle="external", mode=mode)
    r = dict(schema=1, kind="REVIEW", episode=p["episode"], plan_sha256=digest(p),
             evidence_ref=f"fixture-receipt-{i}", evidence_sha256=digest({"e":i}), reviewer="reviewer", review_status="ADJUDICATED",
             outcome=outcome, terminal=terminal, elapsed_ms=elapsed,
             lesson="record result", next_probe="targeted observation")
    if mode == "SYNTHETIC":
        r["review_status"] = "FIXTURE"
    return [p,r]

def report(rows, synthetic=False):
    return summarize(rows,"queue-v1","vc61","n1",synthetic)

def local(result):
    return next(x for x in result["statistics"] if x["scope"]=="LOCAL")

class CompassTest(unittest.TestCase):
    def test_negative_experience_changes_score(self):
        rows = episode(1)
        self.assertAlmostEqual(local(report(rows))["smoothed_gain_rate"],2/3)
        rows += episode(2,"NO_GAIN")
        self.assertAlmostEqual(local(report(rows))["smoothed_gain_rate"],1/2)
    def test_failed_gate_can_be_gain(self):
        self.assertEqual(local(report(episode(1,terminal="FAIL")))["counts"]["GAIN"],1)
    def test_oracle_error_not_negative_hypothesis(self):
        row=local(report(episode(1)+episode(2,"INVALID_ORACLE")))
        self.assertEqual(row["resolved_n"],1)
        self.assertEqual(row["total_elapsed_ms"],2000)
        self.assertEqual(row["counts"]["INVALID_ORACLE"],1)
    def test_retrospective_memory_only(self):
        r=report(episode(1,mode="RETROSPECTIVE"))
        self.assertEqual(r["statistics"],[])
        self.assertEqual(len(r["experience_memory"]),1)
    def test_unreviewed_no_learning(self):
        rows=episode(1); rows[1]["review_status"]="REPORTED"
        self.assertEqual(report(rows)["statistics"],[])
    def test_global_local_separate(self):
        r=report(episode(1)+episode(2,"NO_GAIN",node="n2"))
        self.assertAlmostEqual(local(r)["smoothed_gain_rate"],2/3)
        self.assertEqual(next(x for x in r["statistics"] if x["scope"]=="GLOBAL_MATCHED")["resolved_n"],2)
    def test_no_transfer_candidate_or_protocol(self):
        self.assertEqual(report(episode(1,candidate="vc60")+episode(2,context="other"))["statistics"],[])
    def test_synthetic_isolation(self):
        rows=episode(1,mode="SYNTHETIC")
        self.assertEqual(report(rows)["statistics"],[])
        self.assertEqual(report(rows)["experience_memory"],[])
        self.assertEqual(local(report(rows,True))["resolved_n"],1)
        self.assertEqual(report(episode(2),True)["experience_memory"],[])
    def test_duplicate_episode(self):
        with self.assertRaises(ValueError): replay(episode(1)*2)
    def test_duplicate_unit_across_nodes(self):
        p,r=episode(2,node="n2"); p["unit"]="u1"; r["plan_sha256"]=digest(p)
        with self.assertRaises(ValueError): replay(episode(1)+[p,r])
    def test_reused_evidence(self):
        rows=episode(1)+episode(2,node="n2")
        rows[-1]["evidence_sha256"]=rows[1]["evidence_sha256"]
        with self.assertRaises(ValueError): replay(rows)
    def test_plan_drift(self):
        rows=episode(1); rows[0]["falsifier"]="changed after result"
        with self.assertRaises(ValueError): replay(rows)
    def test_review_before_plan(self):
        with self.assertRaises(ValueError): replay(episode(1)[::-1])
    def test_self_review(self):
        rows=episode(1); rows[1]["reviewer"]="n1"
        with self.assertRaises(ValueError): replay(rows)
    def test_missing_cost_not_zero(self):
        self.assertIsNone(local(report(episode(1,elapsed=None)))["gains_per_minute"])
    def test_bad_cost(self):
        for v in (0,-1,float("nan"),True):
            rows=episode(1); rows[1]["elapsed_ms"]=v
            with self.assertRaises(ValueError): replay(rows)
    def test_not_run_not_gain(self):
        with self.assertRaises(ValueError): replay(episode(1,terminal="NOT_RUN"))
    def test_duplicate_json_keys(self):
        with self.assertRaises(ValueError): unique_pairs([("x",1),("x",2)])
    def test_open_plan(self):
        r=report(episode(1)[:1]); self.assertEqual(r["open_plans"],["e1"])
    def test_replay_deterministic(self):
        rows=episode(1)+episode(2,"INCONCLUSIVE")
        self.assertEqual(report(copy.deepcopy(rows)),report(rows))

if __name__=="__main__": unittest.main()
