import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def load(name,path):
 s=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
drc=load("drc","tools/verification/run_drc.py")
lvs=load("lvs","tools/verification/run_lvs.py")
class VerificationTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.layout=json.loads((ROOT/"tests/fixtures/batch49_layout.json").read_text())
  cls.schematic=json.loads((ROOT/"tests/fixtures/batch49_schematic.json").read_text())
  cls.rules=json.loads((ROOT/"pdk/verification/research_drc_rules.json").read_text())
 def test_drc_fixture_passes_declared_rules(self):
  self.assertEqual(drc.run_drc(self.layout,self.rules)["status"],"no_violations_in_checked_rules")
 def test_drc_detects_min_width(self):
  d={"shapes":[{"id":"thin","layer":"M1","net":"N","rect":[0,0,0.01,0.01]}]}
  self.assertTrue(drc.run_drc(d,self.rules)["violations"])
 def test_lvs_declared_connectivity_matches(self):
  self.assertEqual(lvs.run_lvs(self.layout,self.schematic)["status"],"connectivity_match")
 def test_lvs_detects_terminal_mismatch(self):
  bad=json.loads(json.dumps(self.schematic));bad["nets"][0]["terminals"].append("EXTRA/PIN")
  self.assertEqual(lvs.run_lvs(self.layout,bad)["status"],"connectivity_mismatch")
 def test_reports_are_not_signoff(self):
  self.assertFalse(drc.run_drc(self.layout,self.rules)["signoff"])
  self.assertFalse(lvs.run_lvs(self.layout,self.schematic)["signoff"])
if __name__=="__main__":unittest.main()
