"""Deterministic JSON-compatible layout manifest export."""
def export_layout(cell, rectangles, units="nm"):
    allowed={"nm","um"}
    if units not in allowed: raise ValueError("units must be nm or um")
    output=[]
    for r in rectangles:
        item=dict(r)
        if item["x2"]<=item["x1"] or item["y2"]<=item["y1"]:
            raise ValueError("invalid rectangle bounds")
        output.append(item)
    return {"format":"INCFAB_RECT_LAYOUT_1","cell":cell,"units":units,
            "mask_ready":False,"geometry":output}
