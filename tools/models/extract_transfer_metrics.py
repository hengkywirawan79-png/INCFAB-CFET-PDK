#!/usr/bin/env python3
"""Extract descriptive transfer-curve metrics from supplied data; no curve fitting."""
import argparse,csv,json,math
from collections import defaultdict
from pathlib import Path
def main():
 p=argparse.ArgumentParser(); p.add_argument("dataset",type=Path); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
 groups=defaultdict(list)
 with a.dataset.open(newline="") as f:
  for r in csv.DictReader(f):
   # Transfer curve grouping is deliberately explicit; group by device, run, drain bias and tier.
   for tier,vg,vd,cur in [("N","VGN","VDN","IDN_A"),("P","VGP","VDP","IDP_A")]:
    groups[(tier,r["device_id"],r["wafer_or_simulation_run_id"],r[vd])].append((float(r[vg]),abs(float(r[cur]))))
 out=[]
 for (tier,device,run,vds),pts in groups.items():
  pts.sort(); gm=[]
  for (v0,i0),(v1,i1) in zip(pts,pts[1:]):
   if v1!=v0: gm.append((v1-v0,(i1-i0)/(v1-v0)))
  out.append({"tier":tier,"device_id":device,"run_id":run,"drain_bias_V":float(vds),
   "point_count":len(pts),"max_abs_current_A":max((x[1] for x in pts),default=0.0),
   "max_finite_difference_gm_S":max((abs(x[1]) for x in gm),default=None),
   "metric_status":"descriptive_only","threshold_voltage_extracted":False,
   "subthreshold_slope_extracted":False})
 a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps({"curves":out,"calibrated":False},indent=2)+"\n")
 print(json.dumps({"curves":len(out),"status":"descriptive_metrics_only","calibrated":False},indent=2))
if __name__=="__main__": main()
