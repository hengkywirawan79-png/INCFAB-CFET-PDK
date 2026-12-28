"""Export geometry descriptors with mesh tags for downstream CAD/TCAD adapters."""
import json
from pathlib import Path

def mesh_ready_manifest(geometry_id, primitives, mesh_policy):
    names=[p["name"] for p in primitives]
    if len(names)!=len(set(names)): raise ValueError("Primitive names must be unique")
    tags={r["name"]:r for r in mesh_policy.get("refinement_regions",[])}
    return {
      "format":"INCFAB-MESH-READY-0.1",
      "geometry_id":geometry_id,
      "units":"SI",
      "primitives":primitives,
      "mesh_policy":mesh_policy,
      "export_requirements":[
        "resolve all material IDs",
        "perform Boolean operations and topology repair",
        "check intended contacts and dielectric separation",
        "apply local refinement tags",
        "report mesh convergence"
      ],
      "status":"descriptor_only_not_a_mesh"
    }

def write_manifest(path,manifest):
    Path(path).write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
