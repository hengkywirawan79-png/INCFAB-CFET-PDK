import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class Batch43LogicTests(unittest.TestCase):
    def test_truth_tables(self):
        data=json.loads((ROOT/"pdk/characterization/batch43_logic_conditions.json").read_text())
        expected={"AND2":[0,0,0,1],"OR2":[0,1,1,1],"XOR2":[0,1,1,0]}
        for cell, values in expected.items():
            self.assertEqual([r["Y"] for r in data["truth_tables"][cell]], values)

    def test_topology_files_match_subcircuits(self):
        pairs=[("AND2_X1_BATCH43_TOPOLOGY.json","INCFAB_AND2"),
               ("OR2_X1_BATCH43_TOPOLOGY.json","INCFAB_OR2"),
               ("XOR2_X1_BATCH43_TOPOLOGY.json","INCFAB_XOR2")]
        for filename, subckt in pairs:
            data=json.loads((ROOT/"pdk/standard_cells/architectures"/filename).read_text())
            self.assertEqual(data["subcircuit"],subckt)

    def test_logic_wrapper_defines_all_cells(self):
        text=(ROOT/"models/spice/incfab_logic_primitives.spice").read_text()
        for name in ("INCFAB_INV","INCFAB_NAND2","INCFAB_NOR2","INCFAB_AND2","INCFAB_OR2","INCFAB_XOR2"):
            self.assertIn(".subckt "+name,text)
            self.assertIn(".ends "+name,text)

    def test_decks_reference_expected_cell(self):
        cells={"cfet_and2_transient.cir":"INCFAB_AND2",
               "cfet_or2_transient.cir":"INCFAB_OR2",
               "cfet_xor2_transient.cir":"INCFAB_XOR2"}
        for filename,cell in cells.items():
            text=(ROOT/"tests/spice"/filename).read_text()
            self.assertIn(cell,text)
            self.assertIn("CLOAD Y 0 2f",text)

if __name__=="__main__":
    unittest.main()
