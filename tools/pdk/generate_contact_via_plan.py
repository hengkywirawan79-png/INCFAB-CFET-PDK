"""Create a conceptual contact/via placement plan from CFET layout parameters."""
import argparse,json
from pathlib import Path
def plan(p):
    w=p["sheet_width_nm"]; pitch=p["tier_pitch_nm"]; length=p["sheet_length_nm"]
    cw=p["contact_width_nm"]
    if min(w,pitch,length,cw)<=0 or cw>length:raise ValueError("invalid contact-plan dimensions")
    x=cw/2
    return {"units":"nm","status":"conceptual_centroid_plan_not_routed_layout",
      "placements":[
       {"name":"CNT_N_SD","tier":"N","kind":"contact","center":[x,w/2],"net":"S_N"},
       {"name":"CNT_P_SD","tier":"P","kind":"contact","center":[x,pitch+w/2],"net":"S_P"},
       {"name":"VIA_N_M1","tier":"N","kind":"via","center":[length+6.5,w/2],"net":"S_N"},
       {"name":"VIA_P_M1","tier":"P","kind":"via","center":[length+6.5,pitch+w/2],"net":"S_P"}],
      "assumptions":["contact centroids are illustrative","no enclosure or landing-pad geometry","no vertical access feasibility"],
      "warning":"Placement points are not contact/via shapes, extraction, or manufacturable routing."}
def main():
    a=argparse.ArgumentParser();a.add_argument("--params",default="pdk/layout/default_cell_params.json");a.add_argument("--output",default="cfet_contact_via_plan.json");x=a.parse_args()
    p=json.loads(Path(x.params).read_text());Path(x.output).write_text(json.dumps(plan(p),indent=2))
if __name__=="__main__":main()
