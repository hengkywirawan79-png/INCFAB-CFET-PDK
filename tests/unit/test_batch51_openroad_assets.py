import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("prep",ROOT/"tools/openroad/prepare_platform.py")
prep=importlib.util.module_from_spec(spec);spec.loader.exec_module(prep)
class OpenROADAssetsTests(unittest.TestCase):
 def test_platform_config_declares_library_paths(self):
  s=(ROOT/"pdk/openroad/incfab/config.mk").read_text()
  self.assertIn("TECH_LEF",s);self.assertIn("SC_LEF",s);self.assertIn("LIB_FILES",s)
 def test_example_has_rtl_and_sdc(self):
  self.assertTrue((ROOT/"examples/openroad/inverter/src/incfab_inverter.v").exists())
  self.assertIn("create_clock",(ROOT/"examples/openroad/inverter/constraint.sdc").read_text())
 def test_generates_lef_liberty_and_audit(self):
  import tempfile
  with tempfile.TemporaryDirectory() as d:
   r=prep.prepare(Path(d))
   self.assertTrue((Path(d)/"INCFAB_SC.lef").exists())
   self.assertTrue((Path(d)/"INCFAB_SC.lib").exists())
   self.assertFalse(r["ready_for_place_route"])
 def test_no_false_readiness_claim(self):
  p=ROOT/"pdk/openroad/incfab/README.md"
  self.assertIn("not a complete OpenROAD platform",p.read_text())
if __name__=="__main__":unittest.main()
