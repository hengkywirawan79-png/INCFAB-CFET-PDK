#!/usr/bin/env python3
"""Audit measured/TCAD CFET bias datasets; never generates or labels synthetic data."""
import argparse, csv, json, math
from pathlib import Path

BIAS = ["VDN","VSN","VGN","VBN","VDP","VSP","VGP","VBP"]
CURRENTS = ["IDN_A","IDP_A"]
REQUIRED = BIAS + CURRENTS + ["temperature_K","device_id","wafer_or_simulation_run_id",
 "geometry_revision","process_revision","measurement_or_tcad_tool","uncertainty"]
def audit(path):
    errors=[]; warnings=[]; count=0; devices=set(); runs=set()
    with path.open(newline="") as f:
        reader=csv.DictReader(f)
        missing=[x for x in REQUIRED if x not in (reader.fieldnames or [])]
        if missing: return {"status":"invalid","errors":["missing columns: "+", ".join(missing)],"rows":0}
        for n,row in enumerate(reader,2):
            count+=1; devices.add(row["device_id"]); runs.add(row["wafer_or_simulation_run_id"])
            for key in BIAS+CURRENTS+["temperature_K","uncertainty"]:
                try: value=float(row[key])
                except (TypeError,ValueError): errors.append(f"line {n}: {key} is not numeric"); continue
                if not math.isfinite(value): errors.append(f"line {n}: {key} is not finite")
            try:
                if float(row["temperature_K"]) <= 0: errors.append(f"line {n}: temperature_K must be > 0")
                if float(row["uncertainty"]) < 0: errors.append(f"line {n}: uncertainty must be >= 0")
            except (TypeError,ValueError): pass
            for key in ["device_id","wafer_or_simulation_run_id","geometry_revision","process_revision","measurement_or_tcad_tool"]:
                if not row[key].strip(): errors.append(f"line {n}: {key} is blank")
    if count==0: warnings.append("dataset contains no bias points")
    return {"status":"valid_structure" if not errors else "invalid","rows":count,
      "unique_devices":len(devices),"unique_runs":len(runs),"errors":errors,"warnings":warnings,
      "calibration_performed":False,"synthetic_data_created":False}
def main():
    p=argparse.ArgumentParser(); p.add_argument("dataset",type=Path); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    result=audit(a.dataset); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    if result["status"]!="valid_structure": raise SystemExit(2)
if __name__=="__main__": main()
