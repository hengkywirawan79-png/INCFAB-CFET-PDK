"""Material mapping and candidate AABB overlap screening."""
from models.tcad.box_boolean import intersection_bounds
def assign_materials(regions,material_by_name):
    out=[]
    for r in regions:
        if r["name"] not in material_by_name: raise KeyError("missing material for "+r["name"])
        item=dict(r); item["material_id"]=str(material_by_name[r["name"]]); out.append(item)
    return out
def candidate_interfaces(regions):
    found=[]
    for i,a in enumerate(regions):
        for b in regions[i+1:]:
            overlap=intersection_bounds(a,b)
            if overlap is not None: found.append({"region_a":a["name"],"region_b":b["name"],"overlap_bounds_nm":overlap,"classification":"volume_overlap_requires_resolution"})
    return {"interfaces":found,"method":"aabb_pairwise_overlap_screen","status":"candidate_screen_not_topological_interface_extraction"}
