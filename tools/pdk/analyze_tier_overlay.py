"""Analyze N/P tier overlay from explicitly supplied 2-D bounding boxes."""
import argparse,json
from pathlib import Path

def analyze(n_box,p_box,max_overlay_nm):
    if max_overlay_nm<0: raise ValueError("max_overlay_nm must be nonnegative")
    dx=max(0.0,max(n_box[0]-p_box[2],p_box[0]-n_box[2]))
    dy=max(0.0,max(n_box[1]-p_box[3],p_box[1]-n_box[3]))
    # Signed edge offsets are not a registration vector; use center displacement.
    cn=((n_box[0]+n_box[2])/2,(n_box[1]+n_box[3])/2)
    cp=((p_box[0]+p_box[2])/2,(p_box[1]+p_box[3])/2)
    delta=((cn[0]-cp[0])**2+(cn[1]-cp[1])**2)**0.5
    return {"center_offset_nm":delta,"limit_nm":max_overlay_nm,"passed":delta<=max_overlay_nm,
            "projection_gap_x_nm":dx,"projection_gap_y_nm":dy,"qualification":"2d_bbox_screen_only"}
def main():
    a=argparse.ArgumentParser();a.add_argument("input");a.add_argument("--limit",type=float,required=True);x=a.parse_args()
    d=json.loads(Path(x.input).read_text());r=analyze(d["n_bbox"],d["p_bbox"],x.limit);print(json.dumps(r,indent=2));raise SystemExit(0 if r["passed"] else 1)
if __name__=="__main__":main()
