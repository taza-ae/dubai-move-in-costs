"""Run the shared vectors in tests/vectors.json against the Python library: python -m unittest discover python/tests"""
import json, os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "python"))
import dubai_move_in_costs as m

V = json.load(open(os.path.join(ROOT, "tests", "vectors.json"), encoding="utf-8"))


class Vectors(unittest.TestCase):
    def test_move_in_costs(self):
        for c in V["move_in_costs"]:
            r = m.move_in_costs(**c["input"])
            for k, v in c["expect"].items():
                self.assertEqual(r[k], v, c["name"] + " " + k)
            self.assertEqual([[i["id"], i["amount"], i["bucket"]] for i in r["items"]], c["expect_items"], c["name"])

    def test_buckets_add_up(self):
        for c in V["move_in_costs"]:
            b = m.move_in_costs(**c["input"])["before_keys"]
            self.assertAlmostEqual(b["rent"] + b["returned"] + b["spent"], b["total"], places=2)

    def test_rdc(self):
        for c in V["rdc_claim_fee"]:
            self.assertEqual(m.rdc_claim_fee(c["amount"], c["channel"]), c["expect"])

    def test_errors(self):
        for e in V["errors"]:
            with self.assertRaises(ValueError):
                m.move_in_costs(**e)

    def test_checklist(self):
        r = m.move_in_costs(85000)
        en, ar = m.checklist(r, "en"), m.checklist(r, "ar")
        self.assertEqual(len(en), len(ar))
        self.assertIn("32,295.25", en[-2])
        self.assertIn("32,295.25", ar[-2])
        self.assertTrue(all("taza.ae" in x[-1] for x in (en, ar)))


if __name__ == "__main__":
    unittest.main()
