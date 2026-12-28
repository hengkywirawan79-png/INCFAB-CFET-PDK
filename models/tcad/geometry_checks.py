"""Axis-aligned bounding-box diagnostics; not a substitute for CAD topology checks."""
def intersection_volume(a,b):
    overlap=[]
    for axis in ("x","y","z"):
        alo,ahi=a["bounds_m"][axis]; blo,bhi=b["bounds_m"][axis]
        overlap.append(max(0.0,min(ahi,bhi)-max(alo,blo)))
    return overlap[0]*overlap[1]*overlap[2]

def validate_boxes(boxes, allowed_touch=True, tolerance_m=1e-15):
    issues=[]
    for i,a in enumerate(boxes):
        for b in boxes[i+1:]:
            if a.get("name")==b.get("name"): issues.append("duplicate primitive name")
            vol=intersection_volume(a,b)
            if vol>tolerance_m**3:
                issues.append(f"overlap:{a.get('name')}:{b.get('name')}")
    return issues

def axis_clearance(a,b,axis):
    alo,ahi=a["bounds_m"][axis]; blo,bhi=b["bounds_m"][axis]
    if ahi < blo: return blo-ahi
    if bhi < alo: return alo-bhi
    return 0.0
