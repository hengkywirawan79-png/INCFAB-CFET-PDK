"""Hierarchy manifest assembler; not a binary GDS SREF writer."""
def assemble(top_name,cells,placements):
    if top_name not in cells: raise ValueError("top cell missing")
    normalized=[]
    for p in placements:
        if p["cell"] not in cells: raise ValueError(f"unknown child cell: {p['cell']}")
        if len(p.get("origin_nm",()))!=2: raise ValueError("origin_nm must contain x,y")
        normalized.append({"cell":p["cell"],"origin_nm":[float(v) for v in p["origin_nm"]],
          "rotation_deg":float(p.get("rotation_deg",0.0))})
    return {"top":top_name,"cells":cells,"placements":normalized,"hierarchical":True,"binary_sref_export":False}
