import json
import unittest
from refresh import refresh
from test_experience_compass import episode

def data(rows):
    return "".join(json.dumps(r)+"\n" for r in rows).encode()

class RefreshTest(unittest.TestCase):
    def test_prefix(self):
        old=data(episode(1)); new=old+data(episode(2,node="n2"))
        r=refresh(new,old)
        self.assertEqual(r["events"],4)
        self.assertEqual(r["groups"][0]["global_statistics"][0]["resolved_n"],2)
        self.assertEqual(len(r["groups"][0]["nodes"]),2)
    def test_rewrite(self):
        with self.assertRaises(ValueError): refresh(data(episode(2)),data(episode(1)))
    def test_precommit(self):
        old=data(episode(1)[:1])
        new=old+data(episode(1)[1:])
        self.assertEqual(refresh(new,old,True)["reviews"],1)
        with self.assertRaises(ValueError): refresh(new,b"",True)
    def test_torn(self):
        with self.assertRaises(ValueError): refresh(data(episode(1))[:-1])
    def test_synthetic_not_global_field(self):
        r=refresh(data(episode(1,mode="SYNTHETIC")))
        self.assertEqual(r["groups"][0]["global_statistics"],[])
        self.assertEqual(r["groups"][1]["global_statistics"][0]["resolved_n"],1)
