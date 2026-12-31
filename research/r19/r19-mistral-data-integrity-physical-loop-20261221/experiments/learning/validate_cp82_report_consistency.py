"""Metadata-only CP82 regression oracle. Does not verify device execution or grant authority."""
import unittest
from decimal import Decimal
from collections import Counter

def reserve(latency_ms):
    t = Decimal(str(latency_ms))
    if not t.is_finite() or t < 0:
        raise ValueError("invalid measured latency")
    return {"hard_pass": t <= 120000, "target_pass": t <= 96000,
            "headroom_ms": str(Decimal(120000)-t)}

def profile_status(gates, names, actual_same_run_junit, capture_quiescence,
                   actual_runner_completed, witness_verified):
    """Preserve G25 separate; physical profile already defined at CP79/81.
    Caller must independently verify actual witnesses, not use self-attested booleans."""
    if len(names) != 26 or len(set(names)) != 26 or [g["name"] for g in gates] != names:
        raise ValueError("original gate order")
    if names[23:25] != ["instrumentation_junit_pass","device_process_terminated_after_test"]:
        raise ValueError("original G24/G25 identity")
    if any(g["status"] not in {"PASS","FAIL","NOT_RUN"} for g in gates):
        raise ValueError("noncanonical status")
    return bool(all(g["status"] == "PASS" for i,g in enumerate(gates) if i != 24)
                and actual_same_run_junit and capture_quiescence
                and actual_runner_completed and witness_verified)

def same_measurement(a,b):
    fields = ("session_sha256","package_sha256","envelope_sha256")
    return all(a.get(k) and a.get(k) == b.get(k) for k in fields)

class Tests(unittest.TestCase):
    def setUp(self):
        self.names = [f"gate{i}" for i in range(1,24)] + [
            "instrumentation_junit_pass","device_process_terminated_after_test","gate26"]
        self.gates = [{"name":n,"status":"PASS"} for n in self.names]
        self.gates[24]["status"] = "FAIL" # legacy PID resident, separate
    def test_correct_reserve(self):
        self.assertEqual(reserve("88361.42"),{"hard_pass":True,"target_pass":True,"headroom_ms":"31638.58"})
    def test_target_boundary(self):
        self.assertTrue(reserve(96000)["target_pass"])
        self.assertFalse(reserve("96000.01")["target_pass"])
    def test_hard_boundary(self):
        self.assertTrue(reserve(120000)["hard_pass"])
        self.assertFalse(reserve("120000.01")["hard_pass"])
    def test_invalid(self):
        for v in ("NaN","Inf",-1):
            with self.assertRaises(ValueError): reserve(v)
    def test_legacy_separate(self):
        self.assertTrue(profile_status(self.gates,self.names,True,True,True,True))
        self.assertEqual(self.gates[24]["status"],"FAIL")
    def test_missing_junit(self):
        self.gates[23]["status"]="NOT_RUN"
        self.assertFalse(profile_status(self.gates,self.names,True,True,True,True))
    def test_false_authority(self):
        for flags in [(False,True,True,True),(True,False,True,True),
                      (True,True,False,True),(True,True,True,False)]:
            self.assertFalse(profile_status(self.gates,self.names,*flags))
    def test_noncanonical(self):
        self.gates[24]["status"]="NOT_RUN_PROCESS_RESIDENT_FGS_STOPPED"
        with self.assertRaises(ValueError): profile_status(self.gates,self.names,True,True,True,True)
    def test_order(self):
        self.gates.reverse()
        with self.assertRaises(ValueError): profile_status(self.gates,self.names,True,True,True,True)
    def test_duplicate_run(self):
        a={"session_sha256":"a","package_sha256":"b","envelope_sha256":"c"}
        self.assertTrue(same_measurement(a,dict(a)))
        self.assertFalse(same_measurement(a,{**a,"session_sha256":"d"}))
        self.assertFalse(same_measurement({},{}))

if __name__ == "__main__":
    unittest.main()
