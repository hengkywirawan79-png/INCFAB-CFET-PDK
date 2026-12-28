"""Validate the dependency graph and required controls in the conceptual CFET process flow."""
import argparse,json
from pathlib import Path

def validate(flow):
 steps=flow.get("steps",[]); ids=[s.get("id") for s in steps]; errors=[]
 if len(ids)!=len(set(ids)): errors.append("duplicate process step id")
 known=set(ids); graph={s.get("id"):s.get("depends_on",[]) for s in steps}
 for sid,deps in graph.items():
  for dep in deps:
   if dep not in known: errors.append(f"{sid}: unknown dependency {dep}")
 visiting=set(); visited=set()
 def visit(node):
  if node in visiting: errors.append(f"dependency cycle at {node}"); return
  if node in visited:return
  visiting.add(node)
  for dep in graph.get(node,[]):
   if dep in graph:visit(dep)
  visiting.remove(node);visited.add(node)
 for node in graph:visit(node)
 for s in steps:
  if not s.get("critical_controls"): errors.append(f"{s.get('id')}: missing critical controls")
 return {"ok":not errors,"errors":errors,"step_count":len(steps),"status":"planning_graph_validation_only"}
def main():
 p=argparse.ArgumentParser();p.add_argument("flow",nargs="?",default="pdk/process/cfet_process_flow.json");a=p.parse_args()
 result=validate(json.loads(Path(a.flow).read_text()));print(json.dumps(result,indent=2));raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__":main()
