import unittest
from tools.pdk.check_shape_enclosure import enclosed,check_via
from tools.pdk.check_intertier_clearance import check_intertier
from tools.pdk.estimate_layout_parasitics import parallel_plate_capacitance
from tools.pdk.analyze_tier_overlay import analyze
from tools.pdk.build_physical_regression_report import build

class PhysicalVerificationTests(unittest.TestCase):
 def test_enclosure_pass_and_fail(self):
  self.assertTrue(enclosed([2,2,8,8],[0,0,10,10],2)["passed"])
  self.assertFalse(enclosed([1,1,9,9],[0,0,10,10],2)["passed"])
 def test_via_requires_both_metal_enclosures(self):
  self.assertTrue(check_via([4,4,6,6],[0,0,10,10],[1,1,9,9],1)["passed"])
  self.assertFalse(check_via([4,4,6,6],[0,0,10,10],[5,5,9,9],1)["passed"])
 def test_intertier_gap(self):
  n={"bounds_nm":{"x":[0,2],"y":[0,2],"z":[0,2]}}
  p={"bounds_nm":{"x":[0,2],"y":[0,2],"z":[5,7]}}
  self.assertTrue(check_intertier(n,p,3)["passed"])
 def test_overlay_center_offset(self):
  self.assertTrue(analyze([0,0,10,10],[1,0,11,10],1.1)["passed"])
 def test_capacitance_positive(self):
  self.assertGreater(parallel_plate_capacitance(100,2,3.9)["capacitance_ff"],0)
 def test_report_failure_propagation(self):
  self.assertFalse(build({"drc":{"ok":False}})["passed"])
if __name__=="__main__": unittest.main()
