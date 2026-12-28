#!/usr/bin/env python3
"""Illustrative rectangle-based RC estimator and basic SPEF writer.

Not a field solver, extraction signoff tool, or process-calibrated model.
"""
import argparse, json, math
from pathlib import Path

def _overlap(a1,a2,b1,b2):
    return max(0.0,min(a2,b2)-max(a1,b1))

def extract(design, tech):
    layers=tech["layers"]; nets={}
    shapes=design.get("shapes",[])
    for shape in shapes:
        layer=shape["layer"]
        if layer not in layers: continue
        p=layers[layer]; x1,y1,x2,y2=map(float,shape["rect"])
        dx,dy=x2-x1,y2-y1
        if dx<=0 or dy<=0: raise ValueError("Invalid rectangle: "+shape["id"])
        horizontal=dx>=dy
        length=max(dx,dy); width=min(dx,dy)
        thickness=float(p["thickness_um"])
        if thickness<=0: raise ValueError("Layer thickness must be positive")
        rho=float(p["resistivity_ohm_um"])
        resistance=rho*length/(width*thickness)
        area=dx*dy
        c_area=float(p.get("ground_cap_ff_per_um2",0))*area
        c_edge=float(p.get("fringe_cap_ff_per_um",0))*2*length
        net=shape["net"]
        entry=nets.setdefault(net,{"cap_ff":0.0,"resistors":[],"caps":[]})
        n1=net+":1";n2=net+":2"
        entry["cap_ff"]+=c_area+c_edge
        entry["caps"].append((n1,(c_area+c_edge)/2))
        entry["caps"].append((n2,(c_area+c_edge)/2))
        entry["resistors"].append((n1,n2,resistance,shape["id"]))
    # Explicit contact/via structures add series resistance to their named net.
    for idx,item in enumerate(design.get("contacts_vias",[]),1):
        net=item["net"]; value=float(item["resistance_ohm"])
        if value<0: raise ValueError("Contact/via resistance cannot be negative")
        entry=nets.setdefault(net,{"cap_ff":0.0,"resistors":[],"caps":[]})
        entry["resistors"].append((net+":1",net+":2",value,item.get("id","CV"+str(idx))))
    # Pairwise parallel-edge coupling estimate for same-layer rectangles.
    couplings=[]
    for i,a in enumerate(shapes):
        if a["layer"] not in layers or not a.get("net"): continue
        ax1,ay1,ax2,ay2=map(float,a["rect"])
        for b in shapes[i+1:]:
            if b["layer"]!=a["layer"] or b.get("net")==a.get("net"): continue
            bx1,by1,bx2,by2=map(float,b["rect"])
            gap_x=max(0.0,bx1-ax2,ax1-bx2)
            gap_y=max(0.0,by1-ay2,ay1-by2)
            p=layers[a["layer"]]
            if gap_y>0 and gap_x==0:
                parallel=_overlap(ax1,ax2,bx1,bx2); gap=gap_y
            elif gap_x>0 and gap_y==0:
                parallel=_overlap(ay1,ay2,by1,by2); gap=gap_x
            else: continue
            if parallel<=0 or gap<=0: continue
            c=float(p.get("coupling_cap_ff_per_um",0))*parallel/gap
            if c:
                couplings.append((a["net"]+":1",b["net"]+":1",c))
    for n1,n2,c in couplings:
        nets[n1.split(":")[0]]["cap_ff"]+=c/2
        nets[n2.split(":")[0]]["cap_ff"]+=c/2
    return {"units":{"resistance":"ohm","capacitance":"fF","geometry":"um"},
            "nets":nets,"couplings":couplings,
            "model":"rectangular lumped estimate; illustrative parameters only",
            "signoff":False}

def to_spef(result, design_name="INCFAB_RESEARCH"):
    lines=['*SPEF "IEEE 1481-1998"','*DESIGN "'+design_name+'"',
           '*DATE "research-estimate"','*VENDOR "INCFAB"',
           '*PROGRAM "INCFAB RC estimator"','*VERSION "0.1"',
           '*DESIGN_FLOW "NAME_SCOPE LOCAL"','*DIVIDER /','*DELIMITER :',
           '*BUS_DELIMITER [ ]','*T_UNIT 1 NS','*C_UNIT 1 FF','*R_UNIT 1 OHM']
    for net,data in result["nets"].items():
        lines += ["*D_NET "+net+" "+format(data["cap_ff"],".9g"),"*CONN"]
        lines += ["*CAP"]
        idx=1
        for node,cap in data["caps"]:
            lines.append(f"{idx} {node} {cap:.9g}");idx+=1
        for n1,n2,cap in result["couplings"]:
            if n1.split(":")[0]==net or n2.split(":")[0]==net:
                lines.append(f"{idx} {n1} {n2} {cap:.9g}");idx+=1
        lines += ["*RES"]
        for n1,n2,res,_ in data["resistors"]:
            lines.append(f"{idx} {n1} {n2} {res:.9g}");idx+=1
        lines.append("*END")
    return "\\n".join(lines)+"\\n"

def main():
    p=argparse.ArgumentParser();p.add_argument("design",type=Path);p.add_argument("technology",type=Path)
    p.add_argument("--json",required=True,type=Path);p.add_argument("--spef",required=True,type=Path)
    a=p.parse_args();r=extract(json.loads(a.design.read_text()),json.loads(a.technology.read_text()))
    a.json.parent.mkdir(parents=True,exist_ok=True);a.spef.parent.mkdir(parents=True,exist_ok=True)
    a.json.write_text(json.dumps(r,indent=2)+"\\n");a.spef.write_text(to_spef(r))
    print("Estimated nets:",len(r["nets"]),"couplings:",len(r["couplings"]),"signoff: false")
if __name__=="__main__":main()
