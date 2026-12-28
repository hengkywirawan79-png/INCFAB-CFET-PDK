"""Axis-aligned 3D box intersection and clearance utilities (nm)."""
def _bounds(region):
    b=region["bounds_nm"]
    out={a:(float(b[a][0]),float(b[a][1])) for a in ("x","y","z")}
    if any(v[1]<=v[0] for v in out.values()): raise ValueError("invalid region bounds")
    return out
def intersection_volume(a,b):
    aa,bb=_bounds(a),_bounds(b); lengths=[max(0.0,min(aa[k][1],bb[k][1])-max(aa[k][0],bb[k][0])) for k in ("x","y","z")]
    return lengths[0]*lengths[1]*lengths[2]
def minimum_clearance(a,b):
    aa,bb=_bounds(a),_bounds(b)
    gaps=[max(bb[k][0]-aa[k][1],aa[k][0]-bb[k][1],0.0) for k in ("x","y","z")]
    return sum(v*v for v in gaps)**0.5
def check_no_overlap(regions,layer_pairs):
    forbidden={frozenset(p) for p in layer_pairs}; issues=[]
    for i,a in enumerate(regions):
        for b in regions[i+1:]:
            if frozenset((a.get("layer"),b.get("layer"))) in forbidden:
                vol=intersection_volume(a,b)
                if vol>0: issues.append({"a":a.get("name"),"b":b.get("name"),"intersection_volume_nm3":vol})
    return {"passed":not issues,"issues":issues}
