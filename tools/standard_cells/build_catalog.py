#!/usr/bin/env python3
"""Validate INCFAB standard-cell catalog and emit behavioral Verilog reference models."""
import argparse,json,re
from pathlib import Path
IDENT=re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
def validate(data):
 errors=[]
 if data.get("schema")!="incfab.standard_cell_catalog.v1": errors.append("unsupported catalog schema")
 names=set()
 for cell in data.get("cells",[]):
  name=cell.get("name","")
  if not IDENT.match(name): errors.append("invalid cell name: "+name)
  if name in names: errors.append("duplicate cell: "+name)
  names.add(name)
  pins=cell.get("inputs",[])+cell.get("outputs",[])
  if len(pins)!=len(set(pins)): errors.append(name+": duplicate pin")
  if not cell.get("verilog_body"): errors.append(name+": missing behavioral body")
  if cell.get("kind") not in ("combinational","sequential"): errors.append(name+": invalid kind")
 return errors
def emit_verilog(data):
 out=["// INCFAB CFET research standard-cell behavioral reference library",
      "// Functional models only; not transistor-level or timing-accurate models.",
      "`default_nettype none",""]
 for c in data["cells"]:
  ports=c["inputs"]+c["outputs"]
  out.append("module "+c["name"]+" ("+", ".join(ports)+");")
  for p in c["inputs"]: out.append("  input wire "+p+";")
  if c["kind"]=="sequential" and c["base_name"]=="DLATCH":
   for p in c["outputs"]: out.append("  output reg "+p+";")
  else:
   for p in c["outputs"]:
    out.append("  output "+("reg " if c["kind"]=="sequential" else "wire ")+p+";")
  out.append("  "+c["verilog_body"])
  out.extend(["endmodule",""])
 out.extend(["`default_nettype wire",""])
 return "\\n".join(out)
def main():
 p=argparse.ArgumentParser();p.add_argument("catalog",type=Path);p.add_argument("--verilog",type=Path,required=True);p.add_argument("--audit",type=Path,required=True);a=p.parse_args()
 data=json.loads(a.catalog.read_text());errors=validate(data)
 report={"cell_count":len(data.get("cells",[])),"errors":errors,"status":"catalog_valid" if not errors else "catalog_invalid",
 "drive_strength_variants":data.get("drive_strength_policy",{}),"physical_signoff":False,"timing_signoff":False}
 a.audit.parent.mkdir(parents=True,exist_ok=True);a.verilog.parent.mkdir(parents=True,exist_ok=True)
 a.audit.write_text(json.dumps(report,indent=2)+"\\n")
 if errors: raise SystemExit("\\n".join(errors))
 a.verilog.write_text(emit_verilog(data))
 print(json.dumps(report,indent=2))
if __name__=="__main__":main()
