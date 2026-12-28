import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class Batch44SequentialTests(unittest.TestCase):
    def test_architecture_metadata(self):
        cases = {
            "DLATCH_X1_BATCH44_TOPOLOGY.json": "INCFAB_DLATCH",
            "DFF_X1_BATCH44_TOPOLOGY.json": "INCFAB_DFF",
            "DFFR_X1_BATCH44_TOPOLOGY.json": "INCFAB_DFFR",
            "REG4_X1_BATCH44_TOPOLOGY.json": "INCFAB_REG4",
        }
        for filename, subckt in cases.items():
            data=json.loads((ROOT/"pdk/standard_cells/architectures"/filename).read_text())
            self.assertEqual(data["subcircuit"], subckt)

    def test_subcircuits_declared_and_closed(self):
        source=(ROOT/"models/spice/incfab_sequential_cells.spice").read_text()
        names=("INCFAB_DLATCHR","INCFAB_DLATCH","INCFAB_DFF","INCFAB_DFFR","INCFAB_REG4")
        for name in names:
            self.assertIn(".subckt "+name, source)
            self.assertIn(".ends "+name, source)

    def test_reset_polarity_documented(self):
        data=json.loads((ROOT/"pdk/standard_cells/architectures/DFFR_X1_BATCH44_TOPOLOGY.json").read_text())
        self.assertEqual(data["reset"]["polarity"], "active_low")
        self.assertEqual(data["reset"]["asserted_output"], 0)

    def test_testbenches_reference_cells(self):
        cases={"cfet_dffr_transient.cir":"INCFAB_DFFR",
               "cfet_dlatch_transient.cir":"INCFAB_DLATCH",
               "cfet_reg4_transient.cir":"INCFAB_REG4"}
        for filename, cell in cases.items():
            source=(ROOT/"tests/spice"/filename).read_text()
            self.assertIn(cell, source)
            self.assertIn("tran 2p", source)

if __name__=="__main__":
    unittest.main()
