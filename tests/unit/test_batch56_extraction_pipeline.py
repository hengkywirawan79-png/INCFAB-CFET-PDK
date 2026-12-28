import csv, tempfile, unittest
from pathlib import Path
from tools.models.audit_extraction_dataset import audit
class Batch56Tests(unittest.TestCase):
 def write(self, rows, fields):
  f=tempfile.NamedTemporaryFile(mode="w",newline="",delete=False)
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows); f.close()
  self.addCleanup(lambda: Path(f.name).unlink(missing_ok=True)); return Path(f.name)
 def test_rejects_missing_provenance(self):
  p=self.write([],["VDN","IDN_A"])
  self.assertEqual(audit(p)["status"],"invalid")
 def test_accepts_well_formed_record(self):
  from tools.models.audit_extraction_dataset import REQUIRED
  r={k:"run-a" if k=="wafer_or_simulation_run_id" else "dev-a" if k=="device_id" else "rev-a" if k in ("geometry_revision","process_revision") else "TCAD" if k=="measurement_or_tcad_tool" else "0.01" for k in REQUIRED}
  r["temperature_K"]="300"; r["uncertainty"]="0.001"
  p=self.write([r],REQUIRED)
  self.assertEqual(audit(p)["status"],"valid_structure")
if __name__=="__main__": unittest.main()
