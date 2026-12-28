"""Pairwise spacing checks by layer-pair policy."""
def check_pair_spacing(rectangles, layer_a, layer_b, minimum_nm):
    if minimum_nm<0: raise ValueError("minimum spacing must be nonnegative")
    a=[r for r in rectangles if r["layer"]==layer_a]; b=[r for r in rectangles if r["layer"]==layer_b]
    results=[]
    for ra in a:
        for rb in b:
            dx=max(rb["x1"]-ra["x2"],ra["x1"]-rb["x2"],0.0)
            dy=max(rb["y1"]-ra["y2"],ra["y1"]-rb["y2"],0.0)
            d=(dx*dx+dy*dy)**0.5
            results.append({"a":ra.get("name",""),"b":rb.get("name",""),
                            "spacing_nm":d,"pass":d>=minimum_nm})
    return results
