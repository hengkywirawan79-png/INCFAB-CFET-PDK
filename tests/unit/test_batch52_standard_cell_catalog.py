import importlib.util,json,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("catalog_tool",ROOT/"tools/standard_cells/build_catalog.py")
tool=importlib.util.module_from_spec(spec);spec.loader.exec_module(tool)
class StandardCellCatalogTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.data=json.loads((ROOT/"pdk/standard_cells/incfab_cell_catalog.json").read_text())
 def test_catalog_schema_and_unique_names(self):
  self.assertEqual(tool.validate(self.data),[])
  names=[c["name"] for c in self.data["cells"]]
  self.assertEqual(len(names),len(set(names)))
 def test_logic_families_present(self):
  names={c["base_name"] for c in self.data["cells"]}
  for n in ["INV","BUF","NAND2","NOR2","XOR2","XNOR2","MUX2","AOI21","OAI21","HA","FA"]:
   self.assertIn(n,names)
 def test_sequential_cells_present(self):
  names={c["base_name"] for c in self.data["cells"]}
  for n in ["DLATCH","DFF","DFFR","DFFS","DFFRS"]: self.assertIn(n,names)
 def test_verilog_models_emit(self):
  v=tool.emit_verilog(self.data)
  self.assertIn("module INV_X1",v);self.assertIn("module DFFR_X1",v)
 def test_drive_variants_not_claimed_as_characterized(self):
  self.assertEqual(self.data["drive_strength_policy"]["status"],"planned_only")
 def test_invalid_duplicate_is_detected(self):
  bad=json.loads(json.dumps(self.data));bad["cells"].append(bad["cells"][0])
  self.assertTrue(any("duplicate" in x for x in tool.validate(bad)))
if __name__=="__main__":unittest.main()
