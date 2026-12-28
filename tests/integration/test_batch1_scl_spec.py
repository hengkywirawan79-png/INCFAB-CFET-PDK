import json,unittest
from pathlib import Path
class StandardCellSpecTests(unittest.TestCase):
 def test_required_views_are_declared(self):
  d=json.loads(Path("pdk/standard_cells/view_requirements.json").read_text());names={x["name"] for x in d["views"]};self.assertTrue({"functional_verilog","transistor_netlist","liberty","lef","gdsii","characterization","verification"}<=names)
 def test_cell_catalog_has_families(self):
  d=json.loads(Path("pdk/standard_cells/cell_catalog.json").read_text());self.assertGreaterEqual(len(d["families"]),7)
 def test_inverter_pin_contract(self):
  d=json.loads(Path("pdk/standard_cells/pin_and_net_conventions.json").read_text());self.assertEqual(d["logical_inverter_mapping"]["input"],"A");self.assertEqual(d["logical_inverter_mapping"]["output"],"Y")
if __name__=="__main__":unittest.main()
