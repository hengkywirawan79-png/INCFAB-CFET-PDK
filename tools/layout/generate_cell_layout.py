#!/usr/bin/env python3
"""Generate parameterized research-layout geometry JSON for CFET cells.

This is a template generator, not a transistor-level mask-layout synthesizer.
All dimensions and shapes are explicit illustrative parameters.
"""
import argparse, json
from pathlib import Path

def rect(layer, purpose, x1, y1, x2, y2):
    if x2 <= x1 or y2 <= y1:
        raise ValueError("layout rectangle must have positive area")
    return {"layer": layer, "purpose": purpose, "rect": [x1, y1, x2, y2]}

def build_cell(name, cfg):
    w, h = cfg["width"], cfg["height"]
    shapes = [
        rect("ACTIVE_N", "n_device_region", 0.08, 0.08, w-0.08, h*0.38),
        rect("ACTIVE_P", "p_device_region", 0.08, h*0.62, w-0.08, h-0.08),
        rect("POLY", "gate_placeholder", w*0.46-0.02, 0.06, w*0.46+0.02, h-0.06),
        rect("M1", "vss_rail", 0.04, 0.01, w-0.04, 0.05),
        rect("M1", "vdd_rail", 0.04, h-0.05, w-0.04, h-0.01)
    ]
    pins=[]
    pin_count=max(1,len(cfg.get("inputs",[])))
    for i,p in enumerate(cfg.get("inputs",[])):
        x=(i+1)*w/(pin_count+1)
        shapes.append(rect("M2","input_pin",x-0.02,h*0.42,x+0.02,h*0.58))
        pins.append({"name":p,"direction":"INPUT","layer":"M2",
                     "rect":[x-0.02,h*0.42,x+0.02,h*0.58]})
    x=w*0.88
    shapes.append(rect("M2","output_pin",x-0.02,h*0.42,x+0.02,h*0.58))
    pins.append({"name":"Y","direction":"OUTPUT","layer":"M2",
                 "rect":[x-0.02,h*0.42,x+0.02,h*0.58]})
    pins += [
        {"name":"VSS","direction":"INOUT","use":"GROUND","layer":"M1","rect":[0.04,0.01,w-0.04,0.05]},
        {"name":"VDD","direction":"INOUT","use":"POWER","layer":"M1","rect":[0.04,h-0.05,w-0.04,h-0.01]}
    ]
    return {"name":name,"width":w,"height":h,"site":"INCFAB_CORE_SITE",
            "pins":pins,"shapes":shapes,
            "metadata":{"status":"illustrative_template_geometry",
                        "topology_reference":cfg["topology"],
                        "not_mask_ready":True}}

def generate(data):
    return {"schema":"incfab.research_layout.v1",
            "units":"micron",
            "process_stack_id":data["process_stack_id"],
            "warning":"Illustrative template geometry; not foundry rules or mask-ready layout.",
            "cells": [build_cell(n,c) for n,c in data["cells"].items()]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path)
    p.add_argument("-o","--output",required=True,type=Path)
    a=p.parse_args()
    result=generate(json.loads(a.input.read_text()))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\\n")
if __name__=="__main__": main()
