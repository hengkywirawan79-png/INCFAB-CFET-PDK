"""Analyze transfer CSV with columns vgs_v,id_a."""
import argparse,csv,json
from pathlib import Path
from models.characterization.threshold_extraction import constant_current_vth
from models.characterization.subthreshold_dibl import subthreshold_swing
def main():
 p=argparse.ArgumentParser();p.add_argument("csv_file");p.add_argument("--target-current-a",type=float,required=True);p.add_argument("--ss-min-a",type=float,required=True);p.add_argument("--ss-max-a",type=float,required=True);p.add_argument("--output",default="iv_characterization.json");a=p.parse_args()
 with open(a.csv_file,newline="") as f:rows=list(csv.DictReader(f))
 v=[float(r["vgs_v"]) for r in rows];i=[float(r["id_a"]) for r in rows]
 result={"vth":constant_current_vth(v,i,a.target_current_a),"subthreshold":subthreshold_swing(v,i,a.ss_min_a,a.ss_max_a),"input":str(a.csv_file),"point_count":len(rows),"data_status":"user_supplied_data_not_independently_verified"}
 Path(a.output).write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=="__main__":main()
