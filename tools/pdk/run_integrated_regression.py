"""Run configuration validation and selected lightweight regression hooks."""
import argparse,json,subprocess,sys
from pathlib import Path
from tools.pdk.validate_unified_profile import validate

def run(root="."):
 root=Path(root);checks={"unified_profile":validate(root)}
 commands=[["tools/process/validate_process_flow.py"],["tests/benchmarks/run_model_regression.py"]]
 results=[]
 for cmd in commands:
  path=root/cmd[0]
  if not path.exists():results.append({"command":cmd,"status":"not_run_missing"});continue
  proc=subprocess.run([sys.executable,str(path)],cwd=root,capture_output=True,text=True)
  results.append({"command":cmd,"returncode":proc.returncode,"status":"passed" if proc.returncode==0 else "failed","stdout":proc.stdout[-3000:],"stderr":proc.stderr[-3000:]})
 checks["subprocess_checks"]=results
 checks["ok"]=checks["unified_profile"]["ok"] and all(x.get("status") in ("passed","not_run_missing") for x in results)
 return checks
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--root",default=".");a=p.parse_args();r=run(a.root);print(json.dumps(r,indent=2));raise SystemExit(0 if r["ok"] else 1)
