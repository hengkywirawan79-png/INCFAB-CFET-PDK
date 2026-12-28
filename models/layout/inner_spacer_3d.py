"""Inner-spacer regions adjacent to gate edges in an abstract 3D stack."""
def make_inner_spacers(sheet_bounds,gate_x_edges_nm,spacer_length_nm):
    if spacer_length_nm<=0 or len(gate_x_edges_nm)!=2: raise ValueError("invalid spacer parameters")
    left,right=map(float,gate_x_edges_nm)
    if right<=left: raise ValueError("gate edges must be increasing")
    result=[]
    for i,b in enumerate(sheet_bounds):
        y=list(map(float,b["y"])); z=list(map(float,b["z"]))
        for side,x0,x1 in (("L",left-spacer_length_nm,left),("R",right,right+spacer_length_nm)):
            result.append({"name":f"INNER_SPACER_{i+1}_{side}","layer":"INNER_SPACER",
              "bounds_nm":{"x":[x0,x1],"y":y,"z":z}})
    return result
