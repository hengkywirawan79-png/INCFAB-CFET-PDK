import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location("rc",ROOT/"tools/parasitics/extract_rc.py")
rc=importlib.util.module_from_spec(spec);spec.loader.exec_module(rc)
class ParasiticTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.design=json.loads((ROOT/"tests/fixtures/batch50_rc_layout.json").read_text())
  cls.tech=json.loads((ROOT/"pdk/parasitics/research_rc_technology.json").read_text())
  cls.result=rc.extract(cls.design,cls.tech)
 def test_extracts_all_nets(self):
  self.assertEqual(set(self.result["nets"]),{"VDD","OUT","IN"})
 def test_resistance_is_positive(self):
  self.assertTrue(all(r[2]>0 for n in self.result["nets"].values() for r in n["resistors"]))
 def test_ground_capacitance_nonnegative(self):
  self.assertTrue(all(n["cap_ff"]>=0 for n in self.result["nets"].values()))
 def test_contact_via_resistance_included(self):
  vals=[r[2] for r in self.result["nets"]["OUT"]["resistors"]]
  self.assertIn(4.5,vals)
 def test_coupling_detected(self):
  self.assertGreaterEqual(len(self.result["couplings"]),1)
 def test_spef_header_and_sections(self):
  spef=rc.to_spef(self.result)
  self.assertIn('*SPEF "IEEE 1481-1998"',spef)
  self.assertIn("*D_NET OUT",spef);self.assertIn("*RES",spef);self.assertIn("*CAP",spef)
 def test_explicit_non_signoff(self):
  self.assertFalse(self.result["signoff"])
 def test_invalid_geometry_rejected(self):
  bad={"shapes":[{"id":"bad","layer":"M1","net":"X","rect":[0,0,0,1]}]}
  with self.assertRaises(ValueError):rc.extract(bad,self.tech)
if __name__=="__main__":unittest.main()
