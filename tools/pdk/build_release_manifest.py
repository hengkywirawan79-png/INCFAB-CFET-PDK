"""Generate a deterministic SHA-256 inventory for a research release candidate."""
import argparse,hashlib,json
from pathlib import Path
EXCLUDE={".git","__pycache__",".pytest_cache"}
def build(root):
 root=Path(root);items=[]
 for p in sorted(x for x in root.rglob("*") if x.is_file() and not any(part in EXCLUDE for part in x.parts)):
  if p.name=="release_inventory.json":continue
  data=p.read_bytes();items.append({"path":p.relative_to(root).as_posix(),"size_bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
 return {"project":"INCFAB-CFET-PDK","release":"0.1.0-research-candidate","inventory_type":"source_file_integrity_inventory","file_count":len(items),"files":items}
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--root",default=".");p.add_argument("--output",default="pdk/release/release_inventory.json");a=p.parse_args();r=build(a.root);out=Path(a.root)/a.output;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(r,indent=2)+"\\n");print(f"Wrote {out} ({r['file_count']} files)")
