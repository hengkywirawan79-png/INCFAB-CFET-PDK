#!/usr/bin/env python3
"""Generate an illustrative LEF abstract from INCFAB physical metadata JSON."""
import argparse, json
from pathlib import Path

def rect(r):
    if len(r) != 4 or not all(isinstance(x, (int, float)) for x in r):
        raise ValueError("RECT must contain four numeric coordinates")
    if r[2] <= r[0] or r[3] <= r[1]:
        raise ValueError("RECT must have positive width and height")
    return " ".join(f"{x:g}" for x in r)

def generate(data):
    out = ["VERSION 5.8 ;", "BUSBITCHARS \"[]\" ;", "DIVIDERCHAR \"/\" ;"]
    out += [f"UNITS", f"  DATABASE MICRONS {int(data['units']['database_microns'])} ;", "END UNITS"]
    for layer in data.get("layers", []):
        out += [f"LAYER {layer['name']}", f"  TYPE {layer['type']} ;"]
        if "direction" in layer: out.append(f"  DIRECTION {layer['direction']} ;")
        if "pitch" in layer: out.append(f"  PITCH {layer['pitch']:g} ;")
        if "width" in layer: out.append(f"  WIDTH {layer['width']:g} ;")
        out.append(f"END {layer['name']}")
    for via in data.get("vias", []):
        out.append(f"VIA {via['name']} DEFAULT")
        for shape in via["shapes"]:
            out += [f"  LAYER {shape['layer']} ;", f"  RECT {rect(shape['rect'])} ;"]
        out.append(f"END {via['name']}")
    for site in data.get("sites", []):
        out += [f"SITE {site['name']}", f"  CLASS {site.get('class','CORE')} ;",
                f"  SYMMETRY {site.get('symmetry','X Y')} ;",
                f"  SIZE {site['width']:g} BY {site['height']:g} ;",
                f"END {site['name']}"]
    for macro in data["macros"]:
        out += [f"MACRO {macro['name']}", f"  CLASS {macro.get('class','CORE')} ;",
                f"  ORIGIN {macro.get('origin_x',0):g} {macro.get('origin_y',0):g} ;",
                f"  SIZE {macro['width']:g} BY {macro['height']:g} ;",
                f"  SYMMETRY {macro.get('symmetry','X Y')} ;"]
        if macro.get("site"): out.append(f"  SITE {macro['site']} ;")
        for pin in macro.get("pins", []):
            out += [f"  PIN {pin['name']}", f"    DIRECTION {pin['direction']} ;",
                    f"    USE {pin.get('use','SIGNAL')} ;", "    PORT"]
            for shape in pin.get("shapes", []):
                out += [f"      LAYER {shape['layer']} ;",
                        f"      RECT {rect(shape['rect'])} ;"]
            out += ["    END", f"  END {pin['name']}"]
        if macro.get("obstructions"):
            out.append("  OBS")
            for shape in macro["obstructions"]:
                out += [f"    LAYER {shape['layer']} ;",
                        f"    RECT {rect(shape['rect'])} ;"]
            out.append("  END")
        out.append(f"END {macro['name']}")
    out.append("END LIBRARY")
    return "\n".join(out) + "\n"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input", type=Path)
    p.add_argument("-o","--output",required=True,type=Path)
    a=p.parse_args()
    data=json.loads(a.input.read_text())
    text=generate(data)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(text)
if __name__=="__main__": main()
