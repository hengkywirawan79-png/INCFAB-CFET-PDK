"""Axis-aligned box Boolean primitives; not a general 3-D B-rep kernel."""
AXES=("x","y","z")
def validate_box(box):
    for axis in AXES:
        pair=box["bounds_nm"][axis]
        if len(pair)!=2 or float(pair[1])<=float(pair[0]): raise ValueError(f"invalid {axis} bounds")
    return box
def intersection_bounds(a,b):
    validate_box(a); validate_box(b); out={}
    for axis in AXES:
        lo=max(float(a["bounds_nm"][axis][0]),float(b["bounds_nm"][axis][0]))
        hi=min(float(a["bounds_nm"][axis][1]),float(b["bounds_nm"][axis][1]))
        if hi<=lo: return None
        out[axis]=[lo,hi]
    return out
def box_volume_nm3(bounds):
    return (bounds["x"][1]-bounds["x"][0])*(bounds["y"][1]-bounds["y"][0])*(bounds["z"][1]-bounds["z"][0])
def subtract_box(a,b):
    """Return up to six non-overlapping AABB fragments for a minus b."""
    validate_box(a); validate_box(b); s=a["bounds_nm"]; c=intersection_bounds(a,b)
    if c is None: return [dict(a)]
    x0,x1=s["x"]; y0,y1=s["y"]; z0,z1=s["z"]
    ix0,ix1=c["x"]; iy0,iy1=c["y"]; iz0,iz1=c["z"]
    candidates=[
      {"x":[x0,ix0],"y":[y0,y1],"z":[z0,z1]},{"x":[ix1,x1],"y":[y0,y1],"z":[z0,z1]},
      {"x":[ix0,ix1],"y":[y0,iy0],"z":[z0,z1]},{"x":[ix0,ix1],"y":[iy1,y1],"z":[z0,z1]},
      {"x":[ix0,ix1],"y":[iy0,iy1],"z":[z0,iz0]},{"x":[ix0,ix1],"y":[iy0,iy1],"z":[iz1,z1]}]
    return [{"name":a.get("name","region")+"_CUT_"+str(i),"bounds_nm":v,"layer":a.get("layer"),"material":a.get("material")}
      for i,v in enumerate(candidates) if all(v[k][1]>v[k][0] for k in AXES)]
