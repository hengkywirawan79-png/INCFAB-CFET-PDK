"""Validate core INCFAB PDK JSON configuration consistency.

This checks file presence, JSON syntax, IDs and selected cross-references.
It is not a foundry rule checker, schema validator, or EDA-tool importer.
"""
import argparse,json
from pathlib import Path
def load(root,rel):
    with (root/rel).open(encoding="utf-8") as f:return json.load(f)
def validate(root):
    root=Path(root); errors=[]; loaded={}
    required=["pdk/technology/layers.json","pdk/technology/process_stack.json",
      "pdk/devices/nfet_nanosheet.json","pdk/devices/pfet_nanosheet.json",
      "pdk/devices/cfet_complementary_stack.json","pdk/cells/cfet_inverter.json",
      "pdk/corners/corner_map.json","pdk/symbols/cfet_terminal_map.json","pdk/manifest.json"]
    for rel in required:
        try:loaded[rel]=load(root,rel)
        except Exception as exc:errors.append(f"{rel}: {exc}")
    if errors:return {"ok":False,"errors":errors}
    layers=loaded["pdk/technology/layers.json"]["layers"]
    nums=[(x["layer"],x["datatype"]) for x in layers]
    if len(nums)!=len(set(nums)):errors.append("duplicate layer/datatype pair")
    stack=loaded["pdk/devices/cfet_complementary_stack.json"]
    ids={loaded["pdk/devices/nfet_nanosheet.json"]["device_id"],
         loaded["pdk/devices/pfet_nanosheet.json"]["device_id"]}
    if stack["tiers"]["n_device"] not in ids:errors.append("unresolved N-tier device reference")
    if stack["tiers"]["p_device"] not in ids:errors.append("unresolved P-tier device reference")
    corners=loaded["pdk/corners/corner_map.json"]["corners"]
    if "TT" not in corners:errors.append("missing nominal TT corner")
    return {"ok":not errors,"errors":errors,"files_checked":len(required),
      "layer_count":len(layers),"corner_names":sorted(corners),
      "qualification":"configuration_consistency_only"}
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",default=".");a=p.parse_args()
    result=validate(Path(a.root));print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__":main()
