import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sp=importlib.util.spec_from_file_location("sizing",ROOT/"tools/characterization/analyze_cell_sizing.py")
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
class SizingTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.spec=json.loads((ROOT/"pdk/characterization/device_sizing_study.json").read_text())
 def test_series_parallel_scaling(self):
  self.assertAlmostEqual(m.effective(2.0,2,1),1.0)
  self.assertAlmostEqual(m.effective(2.0,1,3),6.0)
 def test_balanced_inverter_trip(self):
  self.assertAlmostEqual(m.inverter_trip(.8,.3,.3,1.0,1.0),.4)
 def test_sweep_cardinality(self):
  rows=m.evaluate(self.spec)
  self.assertEqual(len(rows),len(self.spec["cells"])*len(self.spec["scale_factors"])**2)
 def test_rankings_per_cell(self):
  rows=m.evaluate(self.spec)
  for cell in self.spec["cells"]:
   self.assertTrue(any(r["cell"]==cell["name"] for r in rows))
 def test_surrogate_boundary_is_explicit(self):
  self.assertIn("not physical sizing",self.spec["status"])
  self.assertTrue(any("not delay" in x for x in self.spec["assumptions"]))
if __name__=="__main__":unittest.main()
