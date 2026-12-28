import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class Batch41AssetTests(unittest.TestCase):
    def test_topology_has_shared_input_and_output(self):
        data = json.loads((ROOT / "pdk/standard_cells/architectures/INV_X1_BATCH41_TOPOLOGY.json").read_text())
        self.assertEqual(data["connections"]["GN"], "IN")
        self.assertEqual(data["connections"]["GP"], "IN")
        self.assertEqual(data["connections"]["DN"], "OUT")
        self.assertEqual(data["connections"]["DP"], "OUT")
        self.assertEqual(data["logic_function"], "OUT = NOT(IN)")

    def test_conditions_are_research_only(self):
        data = json.loads((ROOT / "pdk/characterization/batch41_inverter_conditions.json").read_text())
        self.assertIn("not_process_corner", data["status"])
        self.assertGreater(data["supplies"]["vdd_v"], 0)
        self.assertGreater(data["load"]["capacitance_f"], 0)

    def test_spice_decks_reference_existing_model_and_pin_order(self):
        for name in ("cfet_inverter_dc.cir", "cfet_inverter_transient.cir"):
            content = (ROOT / "tests/spice" / name).read_text()
            self.assertIn('.include "models/spice/incfab_cfet_subckt.spice"', content)
            self.assertIn("XINV OUT 0 IN 0 OUT VDD IN VDD INCFAB_CFET_RESEARCH", content)
            self.assertIn(".end", content.lower())

    def test_audit_discloses_model_limitations(self):
        content = (ROOT / "docs/validation/BATCH41_MODEL_AUDIT.md").read_text()
        self.assertIn("not a calibrated compact model", content)
        self.assertIn("does not validate CFET electrostatics", content)

if __name__ == "__main__":
    unittest.main()
