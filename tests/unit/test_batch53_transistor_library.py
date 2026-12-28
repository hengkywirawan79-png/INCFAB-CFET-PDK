import importlib.util,json,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("batch53",ROOT/"tools/standard_cells/build_transistor_library.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Batch53Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=json.loads((ROOT/"pdk/standard_cells/transistor_architectures.json").read_text())
 def test_catalog_has_28_unique_cells(self):
  names=[x["name"] for x in self.data["cells"]]
  self.assertEqual(len(names),28);self.assertEqual(len(names),len(set(names)))
 def test_nand_stack_order(self):
  s=m.emit_nand(3)
  self.assertIn("XCF1 N1 VSS A VSS Y VDD A VDD",s)
  self.assertIn("XCF3 Y N2 C VSS Y VDD C VDD",s)
 def test_nor_stack_order(self):
  s=m.emit_nor(3)
  self.assertIn("XCF1 Y VSS A VSS P1 VDD A VDD",s)
  self.assertIn("XCF3 Y VSS C VSS Y P2 C VDD",s)
 def test_composite_cells_emitted(self):
  s=m.emit_library()
  for cell in ["INCFAB_MUX2","INCFAB_XOR2","INCFAB_HA","INCFAB_FA","INCFAB_NAND4","INCFAB_NOR4"]:
   self.assertIn(".subckt "+cell,s)
 def test_explicit_research_boundary(self):
  self.assertEqual(self.data["status"],"research_topology_only")
  self.assertIn("not calibrated",self.data["sizing"]["note"])
if __name__=="__main__":unittest.main()
