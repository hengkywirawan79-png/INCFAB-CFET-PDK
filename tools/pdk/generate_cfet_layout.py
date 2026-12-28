"""Generate a conceptual 2-D CFET cell projection and GDSII stream."""
import argparse,json
from pathlib import Path
from models.layout.gdsii_writer import write_gds
LAYER_MAP={"ACTIVE_N":(1,0),"ACTIVE_P":(2,0),"GATE_N":(3,0),"GATE_P":(4,0),
 "CONTACT_N":(5,0),"CONTACT_P":(6,0),"M1":(7,0),"VIA":(8,0),"INTERTIER_DIELECTRIC":(9,0)}
def generate(p):
    for k,v in p.items():
        if isinstance(v,(int,float)) and v<=0:raise ValueError(k+" must be positive")
    w=p["sheet_width_nm"]; length=p["sheet_length_nm"]; pitch=p["tier_pitch_nm"]
    gl=p["gate_length_nm"]; cw=p["contact_width_nm"]; ext=p["gate_extension_nm"]
    if gl>=length or cw>=length:raise ValueError("gate/contact must fit within active length")
    gx=(length-gl)/2; gy=pitch/2
    rects=[
      {"layer":"ACTIVE_N","x1":0,"y1":0,"x2":length,"y2":w},
      {"layer":"ACTIVE_P","x1":0,"y1":pitch,"x2":length,"y2":pitch+w},
      {"layer":"GATE_N","x1":gx,"y1":-ext,"x2":gx+gl,"y2":w+ext},
      {"layer":"GATE_P","x1":gx,"y1":pitch-ext,"x2":gx+gl,"y2":pitch+w+ext},
      {"layer":"CONTACT_N","x1":0,"y1":0,"x2":cw,"y2":w},
      {"layer":"CONTACT_P","x1":0,"y1":pitch,"x2":cw,"y2":pitch+w},
      {"layer":"M1","x1":length+4,"y1":0,"x2":length+9,"y2":w},
      {"layer":"M1","x1":length+4,"y1":pitch,"x2":length+9,"y2":pitch+w}
    ]
    return {"cell":"INCFAB_CFET_ABSTRACT_X1","units":"nm","mask_ready":False,
      "source_drain_mode":p.get("source_drain_mode","separate_tier_contacts"),
      "independent_gate_nets":["G_N","G_P"],"parameters":p,"rectangles":rects,
      "layer_map":{k:list(v) for k,v in LAYER_MAP.items()},
      "limitations":["2D projection only","no true 3D conformal gate","no process-qualified spacing","no LVS extraction"]}
def main():
    a=argparse.ArgumentParser();a.add_argument("--params",default="pdk/layout/default_cell_params.json");a.add_argument("--json",default="cfet_layout.json");a.add_argument("--gds",default="cfet_layout.gds");x=a.parse_args()
    p=json.loads(Path(x.params).read_text());obj=generate(p);Path(x.json).write_text(json.dumps(obj,indent=2))
    write_gds(obj["cell"],obj["rectangles"],LAYER_MAP,path=x.gds)
if __name__=="__main__":main()
