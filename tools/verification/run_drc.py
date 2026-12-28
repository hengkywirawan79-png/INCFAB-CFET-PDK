#!/usr/bin/env python3
"""Small JSON geometry DRC engine for research fixtures; not foundry signoff."""
import argparse,json
from pathlib import Path

def run_drc(design,rules):
    violations=[]
    shapes=design.get("shapes",[])
    for i,a in enumerate(shapes):
        x1,y1,x2,y2=a["rect"]
        if x2<=x1 or y2<=y1:
            violations.append({"rule":"GEOM001","shape":a["id"],"message":"non-positive rectangle"})
            continue
        width=min(x2-x1,y2-y1)
        minimum=rules.get("min_width",{}).get(a["layer"])
        if minimum is not None and width < minimum:
            violations.append({"rule":"WIDTH001","shape":a["id"],"layer":a["layer"],
                               "measured":width,"required":minimum})
        for b in shapes[i+1:]:
            if a["layer"]!=b["layer"] or a.get("net")==b.get("net"): continue
            bx1,by1,bx2,by2=b["rect"]
            dx=max(0.0,bx1-x2,x1-bx2)
            dy=max(0.0,by1-y2,y1-by2)
            if dx==0 and dy==0: continue
            spacing=(dx*dx+dy*dy)**0.5
            required=rules.get("min_spacing",{}).get(a["layer"])
            if required is not None and spacing < required:
                violations.append({"rule":"SPACE001","shapes":[a["id"],b["id"]],
                                   "layer":a["layer"],"measured":round(spacing,9),
                                   "required":required})
    return {"status":"violations" if violations else "no_violations_in_checked_rules",
            "checked_shape_count":len(shapes),"violations":violations,
            "signoff":False}

def main():
    p=argparse.ArgumentParser();p.add_argument("design",type=Path);p.add_argument("rules",type=Path)
    p.add_argument("-o","--output",required=True,type=Path);a=p.parse_args()
    result=run_drc(json.loads(a.design.read_text()),json.loads(a.rules.read_text()))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(result["status"],"violations:",len(result["violations"]))
if __name__=="__main__":main()
