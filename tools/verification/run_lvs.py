#!/usr/bin/env python3
"""Compare declared layout connectivity with a schematic connectivity JSON."""
import argparse,json
from pathlib import Path

def canonical(items):
    return {x["name"]: sorted(set(x["terminals"])) for x in items}

def run_lvs(layout,schematic):
    l=canonical(layout.get("nets",[]));s=canonical(schematic.get("nets",[]))
    missing=sorted(set(s)-set(l));extra=sorted(set(l)-set(s));mismatch=[]
    for net in sorted(set(l)&set(s)):
        if l[net]!=s[net]:
            mismatch.append({"net":net,"layout_terminals":l[net],"schematic_terminals":s[net]})
    ok=not(missing or extra or mismatch)
    return {"status":"connectivity_match" if ok else "connectivity_mismatch",
            "missing_layout_nets":missing,"extra_layout_nets":extra,
            "terminal_mismatches":mismatch,"signoff":False,
            "note":"Declared-connectivity comparison only; not extracted geometric LVS."}

def main():
    p=argparse.ArgumentParser();p.add_argument("layout",type=Path);p.add_argument("schematic",type=Path)
    p.add_argument("-o","--output",required=True,type=Path);a=p.parse_args()
    result=run_lvs(json.loads(a.layout.read_text()),json.loads(a.schematic.read_text()))
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+"\\n")
    print(result["status"])
if __name__=="__main__":main()
