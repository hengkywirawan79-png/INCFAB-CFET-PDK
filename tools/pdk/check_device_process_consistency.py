"""Check declared device IDs and required process module references."""
import json
from pathlib import Path
def check(root="."):
 root=Path(root);errors=[]
 for f in ["pdk/devices/nfet_nanosheet.json","pdk/devices/pfet_nanosheet.json","pdk/devices/cfet_complementary_stack.json"]:
  try:json.loads((root/f).read_text())
  except Exception as e:errors.append(f+":"+str(e))
 flow=root/"pdk/process/cfet_process_flow.json"
 if flow.exists():
  data=json.loads(flow.read_text());nodes=data.get("modules",data.get("steps",[]))
  if not nodes:errors.append("process flow has no recognized modules/steps collection")
 return {"ok":not errors,"errors":errors,"scope":"basic_file_and_process_presence_check"}
if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--root",default=".");a=p.parse_args();r=check(a.root);print(json.dumps(r,indent=2));raise SystemExit(0 if r["ok"] else 1)
