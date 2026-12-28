#!/usr/bin/env python3
"""Generate research standard-cell LEF/Liberty and audit OpenROAD prerequisites."""
import argparse, importlib.util, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def prepare(out):
    lef_data=json.loads((ROOT/"pdk/lef/incfab_physical_abstracts.json").read_text())
    lib_data=json.loads((ROOT/"pdk/liberty/incfab_research_library.json").read_text())
    lef=load_module("incfab_lef","tools/lef/generate_lef.py")
    liberty=load_module("incfab_liberty","tools/liberty/generate_liberty.py")
    out.mkdir(parents=True,exist_ok=True)
    (out/"INCFAB_SC.lef").write_text(lef.generate(lef_data))
    (out/"INCFAB_SC.lib").write_text(liberty.generate(lib_data))
    tech=ROOT/"pdk/openroad/incfab/tech/INCFAB_TECH_PLACEHOLDER.lef"
    report={"generated":["INCFAB_SC.lef","INCFAB_SC.lib"],
            "standard_cell_count":len(lef_data.get("macros",[])),
            "liberty_cell_count":len(lib_data.get("cells",[])),
            "technology_lef_present":tech.exists(),
            "ready_for_place_route":False,
            "blocking_items":["process technology LEF","validated RC extraction technology",
                "complete pin-access and routing rules","qualified cell geometry and timing data"]}
    (out/"platform_audit.json").write_text(json.dumps(report,indent=2)+"\\n")
    return report
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",type=Path,default=ROOT/"build/openroad/incfab")
    a=p.parse_args();r=prepare(a.output)
    print(json.dumps(r,indent=2))
    print("OpenROAD place-and-route readiness:",r["ready_for_place_route"])
if __name__=="__main__":main()
