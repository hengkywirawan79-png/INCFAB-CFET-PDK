import importlib.util, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("layoutgen",ROOT/"tools/layout/generate_cell_layout.py")
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class LayoutGeneratorTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cfg=json.loads((ROOT/"pdk/layout/cell_layout_templates.json").read_text())
  cls.out=mod.generate(cfg)
 def test_all_template_cells_generated(self):
  names={c["name"] for c in self.out["cells"]}
  self.assertEqual(names,{"INV_X1","NAND2_X1","NOR2_X1","AND2_X1","OR2_X1","XOR2_X1","DLATCH_X1","DFF_X1"})
 def test_power_ground_and_signal_pins(self):
  for cell in self.out["cells"]:
   names={p["name"] for p in cell["pins"]}
   self.assertIn("VDD",names); self.assertIn("VSS",names); self.assertIn("Y",names)
 def test_geometry_is_positive(self):
  for cell in self.out["cells"]:
   for shape in cell["shapes"]:
    x1,y1,x2,y2=shape["rect"]
    self.assertGreater(x2,x1); self.assertGreater(y2,y1)
 def test_not_mask_ready_flag(self):
  self.assertTrue(all(c["metadata"]["not_mask_ready"] for c in self.out["cells"]))
if __name__=="__main__": unittest.main()
