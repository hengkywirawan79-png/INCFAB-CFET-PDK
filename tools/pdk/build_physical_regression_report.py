"""Combine independently generated physical-screen results into a report."""
import argparse,json
from pathlib import Path

def build(results):
    failed=[name for name,result in results.items() if not result.get("passed",result.get("ok",result.get("valid_record_framing",False)))]
    return {"profile":"INCFAB_PV_CONCEPT_R01","checks":results,"failed_checks":failed,
      "passed":not failed,"status":"conceptual_screen_only","not_performed":["foundry DRC","LVS","3-D field solving","parasitic extraction","TCAD correlation","silicon validation"]}
def main():
    p=argparse.ArgumentParser();p.add_argument("inputs",nargs="+");p.add_argument("--output",default="physical_regression_report.json");a=p.parse_args()
    data={Path(f).stem:json.loads(Path(f).read_text()) for f in a.inputs};r=build(data);Path(a.output).write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2));raise SystemExit(0 if r["passed"] else 1)
if __name__=="__main__":main()
