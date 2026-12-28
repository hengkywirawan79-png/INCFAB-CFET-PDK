import unittest
from tools.pdk.generate_cfet_layout import generate
from tools.pdk.check_layout_constraints import check
from tools.pdk.extract_layout_connectivity import extract
from tools.pdk.inspect_layout_gds import inspect
import json
from pathlib import Path
class Batch33Tests(unittest.TestCase):
 def setUp(self):
  self.p=json.loads(Path("pdk/layout/default_cell_params.json").read_text())
  self.c=json.loads(Path("pdk/layout/layout_constraints.json").read_text())
  self.l=generate(self.p)
 def test_independent_gates_and_tiers(self):
  layers={r["layer"] for r in self.l["rectangles"]}
  self.assertTrue({"ACTIVE_N","ACTIVE_P","GATE_N","GATE_P"}<=layers)
  self.assertEqual(self.l["independent_gate_nets"],["G_N","G_P"])
 def test_constraint_checker(self):
  self.assertTrue(check(self.l,self.c)["ok"])
 def test_invalid_dimensions(self):
  p=dict(self.p);p["gate_length_nm"]=40
  with self.assertRaises(ValueError):generate(p)
 def test_explicit_connectivity(self):
  self.assertEqual(len(extract(self.l)["terminals"]),6)
 def test_gds_framing(self):
  r=inspect(self.l);self.assertTrue(r["valid_record_framing"],r)
  self.assertEqual(r["boundary_count"],len(self.l["rectangles"]))
if __name__=="__main__":unittest.main()
