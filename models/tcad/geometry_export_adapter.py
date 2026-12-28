"""Export region descriptors to a solver-neutral TCAD geometry manifest."""
import json
from pathlib import Path
from models.tcad.box_boolean import validate_box
def build_manifest(geometry,mesh=None,interfaces=None):
    regions=[]
    for r in geometry["regions"]:
        validate_box(r)
        regions.append({"name":r["name"],"material_id":r.get("material_id",r.get("material","UNASSIGNED")),
          "bounds_nm":r["bounds_nm"],"geometry_kind":r.get("kind","axis_aligned_box")})
    names=[r["name"] for r in regions]
    if len(names)!=len(set(names)): raise ValueError("region names must be unique")
    return {"format":"INCFAB-TCAD-GEOMETRY-0.1","geometry_id":geometry.get("geometry_id","unnamed"),"units":"nm",
      "regions":regions,"mesh_constraints":mesh or {},"candidate_interfaces":interfaces or {},
      "required_downstream_steps":["resolve Boolean topology","create conformal interfaces","convert nm to solver units",
        "generate and quality-check volume mesh","assign contacts and boundary conditions","perform mesh convergence study"],
      "status":"solver_neutral_descriptor_not_simulation_ready"}
def write_manifest(path,manifest):
    Path(path).write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
