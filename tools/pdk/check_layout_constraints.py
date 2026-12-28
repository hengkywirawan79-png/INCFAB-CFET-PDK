"""Check selected geometric constraints on generated conceptual rectangles."""
import argparse,json
from pathlib import Path
def check(layout,constraints):
    p=layout["parameters"];m=constraints["minimums"];errors=[]
    if p["contact_width_nm"]<m["contact_width_nm"]:errors.append("contact width below configured illustrative minimum")
    if p["gate_length_nm"]>=p["sheet_length_nm"]:errors.append("gate length does not fit active length")
    if p["tier_pitch_nm"]-p["sheet_width_nm"]<m["n_to_p_projection_spacing_nm"]:errors.append("projected N/P active spacing too small")
    names=[r["layer"] for r in layout["rectangles"]]
    if "GATE_N" not in names or "GATE_P" not in names:errors.append("independent tier gates missing")
    if layout.get("source_drain_mode") not in ("separate_tier_contacts","shared_epitaxy_concept"):errors.append("unknown source/drain mode")
    return {"ok":not errors,"errors":errors,"qualification":"conceptual_geometry_checks_only"}
def main():
    a=argparse.ArgumentParser();a.add_argument("layout_json");a.add_argument("--rules",default="pdk/layout/layout_constraints.json");x=a.parse_args()
    r=check(json.loads(Path(x.layout_json).read_text()),json.loads(Path(x.rules).read_text()));print(json.dumps(r,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
