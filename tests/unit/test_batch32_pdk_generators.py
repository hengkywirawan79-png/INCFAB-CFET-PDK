import json,tempfile,unittest
from pathlib import Path
from tools.pdk.generate_symbol import render
from tools.pdk.generate_inverter_netlist import generate
from tools.pdk.load_corner import apply_corner
from tools.pdk.validate_library import validate
class Batch32Tests(unittest.TestCase):
 def test_symbol_svg_contains_all_pins(self):
  m=json.loads(Path("pdk/symbols/cfet_terminal_map.json").read_text())
  s=render(m);self.assertTrue(s.startswith("<svg"));self.assertIn("G_N",s);self.assertIn("TH",s)
 def test_netlist_corner_validation(self):
  s=generate(".", "TT");self.assertIn("INCFAB_CFET_RESEARCH",s)
  with self.assertRaises(ValueError):generate(".","BAD")
 def test_corner_mapping(self):
  b={"beta_n_a_v2":1.0,"beta_p_a_v2":1.0,"vth_n_v":0.3,"vth_p_abs_v":0.3}
  r=apply_corner(b,"pdk/corners/corner_map.json","FF")
  self.assertAlmostEqual(r["beta_n_a_v2"],1.15);self.assertAlmostEqual(r["vth_p_abs_v"],0.285)
 def test_library_manifest(self):
  r=validate(".");self.assertTrue(r["ok"],r["errors"])
if __name__=="__main__":unittest.main()
