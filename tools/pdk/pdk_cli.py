"""Small standard-library command line entry point for the INCFAB research PDK."""
import argparse,json,sys
from pathlib import Path
from tools.pdk.validate_unified_profile import validate

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("command",choices=["validate","manifest"]);p.add_argument("--root",default=".");a=p.parse_args();root=Path(a.root)
 if a.command=="validate":
  result=validate(root);print(json.dumps(result,indent=2));return 0 if result["ok"] else 1
 paths=sorted(x for x in root.rglob("*") if x.is_file() and ".git" not in x.parts)
 print(json.dumps({"project":"INCFAB-CFET-PDK","file_count":len(paths),"paths":[str(x.relative_to(root)) for x in paths]},indent=2));return 0
if __name__=="__main__":sys.exit(main())
