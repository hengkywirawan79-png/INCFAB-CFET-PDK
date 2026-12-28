import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class Batch42LogicAssetTests(unittest.TestCase):
    def read_json(self, path):
        return json.loads((ROOT / path).read_text(encoding="utf-8"))

    def test_nand_topology_series_n_parallel_p(self):
        data = self.read_json("pdk/standard_cells/architectures/NAND2_X1_BATCH42_TOPOLOGY.json")
        self.assertEqual(data["instances"]["X1"]["DN"], "NX")
        self.assertEqual(data["instances"]["X2"]["SN"], "NX")
        self.assertEqual(data["instances"]["X1"]["DP"], "Y")
        self.assertEqual(data["instances"]["X2"]["DP"], "Y")

    def test_nor_topology_parallel_n_series_p(self):
        data = self.read_json("pdk/standard_cells/architectures/NOR2_X1_BATCH42_TOPOLOGY.json")
        self.assertEqual(data["instances"]["X1"]["DN"], "Y")
        self.assertEqual(data["instances"]["X2"]["DN"], "Y")
        self.assertEqual(data["instances"]["X1"]["DP"], "PX")
        self.assertEqual(data["instances"]["X2"]["SP"], "PX")

    def test_truth_tables(self):
        data = self.read_json("pdk/characterization/batch42_logic_conditions.json")
        self.assertEqual([r["Y"] for r in data["truth_tables"]["NAND2"]], [1,1,1,0])
        self.assertEqual([r["Y"] for r in data["truth_tables"]["NOR2"]], [1,0,0,0])

    def test_spice_instances_match_pin_order(self):
        for name in ("cfet_nand2_transient.cir", "cfet_nor2_transient.cir"):
            text = (ROOT / "tests/spice" / name).read_text()
            self.assertEqual(text.count("INCFAB_CFET_RESEARCH"), 2)
            self.assertIn("CLOAD Y 0 2f", text)
            self.assertIn("wrdata results/batch42/", text)

if __name__ == "__main__":
    unittest.main()
