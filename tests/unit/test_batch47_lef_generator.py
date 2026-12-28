import importlib.util, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("lefgen",ROOT/"tools/lef/generate_lef.py")
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class LefGeneratorTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=json.loads((ROOT/"pdk/lef/incfab_physical_abstracts.json").read_text())
  cls.text=mod.generate(cls.data)
 def test_header_and_units(self):
  self.assertIn("VERSION 5.8 ;",self.text)
  self.assertIn("DATABASE MICRONS 1000 ;",self.text)
 def test_routing_layers_and_via(self):
  self.assertIn("LAYER M1",self.text); self.assertIn("VIA VIA12 DEFAULT",self.text)
 def test_macro_and_pin_geometry(self):
  self.assertIn("MACRO INV_X1",self.text)
  self.assertIn("PIN VDD",self.text); self.assertIn("USE POWER ;",self.text)
 def test_obstruction_and_second_cell(self):
  self.assertIn("  OBS",self.text); self.assertIn("MACRO NAND2_X1",self.text)
 def test_invalid_rectangle_rejected(self):
  with self.assertRaises(ValueError): mod.rect([0,0,0,1])
if __name__=="__main__": unittest.main()
