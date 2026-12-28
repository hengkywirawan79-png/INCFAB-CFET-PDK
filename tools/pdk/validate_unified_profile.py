"""Check unified profile references and required subsystem files."""
import json
from pathlib import Path
REQUIRED=["pdk/manifest.json","pdk/technology/layers.json","pdk/technology/process_stack.json","pdk/devices/nfet_nanosheet.json","pdk/devices/pfet_nanosheet.json","pdk/devices/cfet_complementary_stack.json","pdk/corners/corner_map.json","pdk/process/cfet_process_flow.json","pdk/layout/physical_architecture.json","pdk/verification/physical_verification_profile.json","pdk/characterization/iv_dataset_schema.json","pdk/reliability/reliability_model_assumptions.json"]
def validate(root="."):
 root=Path(root);errors=[];loaded={}
 for rel in REQUIRED:
  path=root/rel
  if not path.is_file():errors.append("missing:"+rel);continue
  if path.suffix==".json":
   try:loaded[rel]=json.loads(path.read_text(encoding="utf-8"))
   except Exception as e:errors.append("invalid_json:"+rel+":"+str(e))
 profile=root/"pdk/integration/unified_pdk_profile.json"
 if profile.exists():
  p=json.loads(profile.read_text());
  for name,rel in p.get("subsystems",{}).items():
   if not (root/rel).exists():errors.append("missing_subsystem:"+name+":"+rel)
 registry=root/"pdk/integration/device_model_registry.json"
 if registry.exists():
  reg=json.loads(registry.read_text())
  for d in reg.get("devices",[]):
   if not (root/d["config"]).is_file():errors.append("unresolved_device:"+d["id"])
 return {"ok":not errors,"errors":errors,"required_files":len(REQUIRED),"loaded_json":len(loaded),"scope":"file_and_reference_consistency_only"}
if __name__=="__main__":
 import argparse
 a=argparse.ArgumentParser();a.add_argument("--root",default=".");args=a.parse_args();r=validate(args.root);print(json.dumps(r,indent=2));raise SystemExit(0 if r["ok"] else 1)
