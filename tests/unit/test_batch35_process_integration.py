import json,unittest
from pathlib import Path
from tools.process.validate_process_flow import validate

class ProcessFlowTests(unittest.TestCase):
 def test_repository_flow_graph(self):
  flow=json.loads(Path("pdk/process/cfet_process_flow.json").read_text())
  self.assertTrue(validate(flow)["ok"])
 def test_unknown_dependency_fails(self):
  self.assertFalse(validate({"steps":[{"id":"A","depends_on":["MISSING"],"critical_controls":["x"]}]})["ok"])
 def test_cycle_fails(self):
  flow={"steps":[{"id":"A","depends_on":["B"],"critical_controls":["x"]},{"id":"B","depends_on":["A"],"critical_controls":["y"]}]}
  self.assertFalse(validate(flow)["ok"])
if __name__=="__main__":unittest.main()
