import unittest
from eval_leakage_graph import run

class DecemberRegression(unittest.TestCase):
    def test_many_split_pairs_preserve_counts_and_bound_witnesses(self):
        rows=[{"id":str(i),"split":str(i),"content_sha256":"a"*64} for i in range(30)]
        result=run({"records":rows})
        self.assertEqual(result["leaking_component_count"],1)
        component=result["components"][0]
        self.assertEqual(len(component["records"]),30)
        self.assertEqual(len(component["witnesses"]),200)
        self.assertEqual(component["omitted_split_pair_witnesses"],235)
        self.assertTrue(all(w["path"] for w in component["witnesses"]))
