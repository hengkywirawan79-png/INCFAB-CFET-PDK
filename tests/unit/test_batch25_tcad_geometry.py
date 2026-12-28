import unittest
from models.tcad.box_boolean import intersection_bounds,subtract_box,box_volume_nm3
from models.layout.polygon_extrusion import extrude_polygon
from models.layout.cfet_solid_builder import build_cfet_solids
from models.layout.conformal_gate_surface import rectangular_sheet_gate_surface
from models.layout.shared_epitaxy_solid import shared_epitaxy_envelope
from models.tcad.material_interface_regions import assign_materials,candidate_interfaces
from models.tcad.adaptive_mesh_regions import refinement_regions
from models.tcad.geometry_export_adapter import build_manifest
class Batch25Tests(unittest.TestCase):
 def test_subtraction_volume(self):
  a={"name":"a","bounds_nm":{"x":[0,10],"y":[0,10],"z":[0,10]}}; b={"name":"b","bounds_nm":{"x":[2,8],"y":[2,8],"z":[2,8]}}
  self.assertAlmostEqual(sum(box_volume_nm3(p["bounds_nm"]) for p in subtract_box(a,b)),784)
 def test_intersection(self):
  a={"name":"a","bounds_nm":{"x":[0,2],"y":[0,2],"z":[0,2]}}; b={"name":"b","bounds_nm":{"x":[1,3],"y":[1,3],"z":[1,3]}}
  self.assertEqual(box_volume_nm3(intersection_bounds(a,b)),1)
 def test_polygon_prism(self): self.assertEqual(extrude_polygon("p",[(0,0),(2,0),(2,2),(0,2)],0,3)["bounds_nm"]["z"],[0.0,3.0])
 def test_cfet_builder(self): self.assertGreater(len(build_cfet_solids()["regions"]),0)
 def test_gate_scaffold(self): self.assertGreater(len(rectangular_sheet_gate_surface(0,10,-2,2,-1,1,1,4)["points_nm"]),0)
 def test_epitaxy(self): self.assertEqual(shared_epitaxy_envelope("sd",(2,8),(-2,2),(-1,1),3)["bounds_nm"]["x"],[-1,11])
 def test_material_mesh_export(self):
  r=[{"name":"a","bounds_nm":{"x":[0,2],"y":[0,2],"z":[0,2]}},{"name":"b","bounds_nm":{"x":[1,3],"y":[1,3],"z":[1,3]}}]
  m=assign_materials(r,{"a":"Si","b":"SiO2"}); i=candidate_interfaces(m); mesh=refinement_regions(m)
  self.assertEqual(build_manifest({"geometry_id":"test","regions":m},mesh,i)["units"],"nm")
  self.assertEqual(len(i["interfaces"]),1)
if __name__=="__main__": unittest.main()
