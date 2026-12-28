"""Run a JSON-configured screening calculation; inputs are not auto-calibrated."""
import argparse,json
from pathlib import Path
from models.reliability.aging_models import bti_threshold_shift,hci_damage
from models.reliability.dielectric_tddb import weibull_failure_probability
from models.reliability.electromigration import black_mttf_seconds
from models.reliability.thermal_reliability import two_tier_temperature

def evaluate(c):
 out={}
 if "bti" in c:out["bti_delta_vth_v"]=bti_threshold_shift(**c["bti"])
 if "hci" in c:out["hci_damage_index"]=hci_damage(**c["hci"])
 if "tddb" in c:out["tddb_failure_probability"]=weibull_failure_probability(**c["tddb"])
 if "electromigration" in c:out["electromigration_mttf_s"]=black_mttf_seconds(**c["electromigration"])
 if "thermal" in c:out["thermal"]=two_tier_temperature(**c["thermal"])
 out["status"]="screening_calculation_not_lifetime_prediction"
 return out
def main():
 p=argparse.ArgumentParser();p.add_argument("input_json");p.add_argument("--output",default="reliability_screen.json");a=p.parse_args();r=evaluate(json.loads(Path(a.input_json).read_text()));Path(a.output).write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
if __name__=="__main__":main()
