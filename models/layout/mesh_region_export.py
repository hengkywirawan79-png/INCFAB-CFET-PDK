"""Solver-neutral region manifest export for downstream mesh adapters."""
def export_mesh_regions(regions,cell_name="INCFAB_CFET_REF_3D"):
    output=[]
    for r in regions:
        b=r["bounds_nm"]
        for axis in ("x","y","z"):
            if len(b[axis])!=2 or float(b[axis][1])<=float(b[axis][0]): raise ValueError("invalid region extent")
        output.append({"name":r["name"],"material_region":r.get("layer",r.get("kind","UNSPECIFIED")),
          "bounds_nm":{a:[float(v) for v in b[a]] for a in ("x","y","z")}})
    return {"schema":"INCFAB_MESH_REGION_MANIFEST_1","cell":cell_name,"units":"nm",
      "regions":output,"mesh_generated":False,"boolean_unions_performed":False}
