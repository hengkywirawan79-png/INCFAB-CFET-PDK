import json,tempfile,unittest
from pathlib import Path
from tools.pdk.validate_unified_profile import validate
class UnifiedPdkTests(unittest.TestCase):
 def test_missing_required_files_reported(self):
  with tempfile.TemporaryDirectory() as d:
   result=validate(d);self.assertFalse(result["ok"]);self.assertTrue(result["errors"])
 def test_profile_json_parses(self):
  path=Path("pdk/integration/unified_pdk_profile.json");data=json.loads(path.read_text());self.assertEqual(data["release"],"0.1.0-research-candidate")
 def test_registry_references_exist(self):
  reg=json.loads(Path("pdk/integration/device_model_registry.json").read_text())
  for item in reg["devices"]:self.assertTrue(Path(item["config"]).is_file())
if __name__=="__main__":unittest.main()
