"""Apply illustrative PDK corner multipliers to a Python compact-model parameter dict."""
import argparse,json
from pathlib import Path
def apply_corner(base,corner_file,name):
    obj=json.loads(Path(corner_file).read_text(encoding="utf-8"))
    if name not in obj["corners"]:raise ValueError("unknown corner: "+name)
    f=obj["corners"][name]; out=dict(base)
    if "beta_n_a_v2" in out:out["beta_n_a_v2"]*=f["mobility_n"]
    if "beta_p_a_v2" in out:out["beta_p_a_v2"]*=f["mobility_p"]
    if "vth_n_v" in out:out["vth_n_v"]*=f["vth_n"]
    if "vth_p_abs_v" in out:out["vth_p_abs_v"]*=f["vth_p"]
    if "cox_n_f" in out:out["cox_n_f"]*=f["cox"]
    if "cox_p_f" in out:out["cox_p_f"]*=f["cox"]
    out["selected_corner"]=name
    out["corner_status"]=obj.get("status","unspecified")
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument("base_json");p.add_argument("--corner-file",default="pdk/corners/corner_map.json");p.add_argument("--corner",default="TT");p.add_argument("--output",default="corner_params.json");a=p.parse_args()
    base=json.loads(Path(a.base_json).read_text(encoding="utf-8"))
    Path(a.output).write_text(json.dumps(apply_corner(base,a.corner_file,a.corner),indent=2),encoding="utf-8")
if __name__=="__main__":main()
