"""Basic 3D axis-aligned region checks; no Boolean solid kernel."""
def validate_region(region):
    b=region["bounds_nm"]
    for axis in ("x","y","z"):
        if len(b[axis])!=2 or float(b[axis][1])<=float(b[axis][0]):
            raise ValueError(f"invalid {axis} bounds for {region.get('name','region')}")
    return True
def overlap_3d(a,b,touching=False):
    def separated(axis):
        if touching: return a["bounds_nm"][axis][1]<b["bounds_nm"][axis][0] or b["bounds_nm"][axis][1]<a["bounds_nm"][axis][0]
        return a["bounds_nm"][axis][1]<=b["bounds_nm"][axis][0] or b["bounds_nm"][axis][1]<=a["bounds_nm"][axis][0]
    return not any(separated(axis) for axis in ("x","y","z"))
def check_region_set(regions,forbidden_pairs=()):
    for r in regions: validate_region(r)
    violations=[]
    forbidden={frozenset(pair) for pair in forbidden_pairs}
    for i,a in enumerate(regions):
        for b in regions[i+1:]:
            if frozenset((a.get("layer"),b.get("layer"))) in forbidden and overlap_3d(a,b):
                violations.append({"a":a.get("name"),"b":b.get("name"),"reason":"forbidden_layer_overlap"})
    return {"passed":not violations,"violations":violations}
