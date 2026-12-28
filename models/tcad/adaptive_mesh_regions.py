"""Create solver-neutral local mesh-refinement boxes."""
def refinement_regions(regions,margin_nm=2.0,base_size_nm=2.0,interface_size_nm=0.5):
    margin=float(margin_nm); base=float(base_size_nm); fine=float(interface_size_nm)
    if margin<0 or base<=0 or fine<=0 or fine>base: raise ValueError("invalid mesh sizes")
    out=[]
    for r in regions:
        b=r["bounds_nm"]
        out.append({"name":"REFINE_"+r["name"],"bounds_nm":{a:[float(b[a][0])-margin,float(b[a][1])+margin] for a in ("x","y","z")},
          "target_element_size_nm":fine if any(t in r["name"].lower() for t in ("gate","spacer")) else base,
          "priority":"local","source_region":r["name"]})
    return {"units":"nm","regions":out,"global_target_element_size_nm":base,"status":"mesh_constraints_only_not_mesh"}
