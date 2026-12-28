"""Minimal rule checks for abstract rectangular CFET layout."""
from models.layout.geometry import Rect

def run_drc(rectangles, rules):
    rects=[r if isinstance(r,Rect) else Rect(**r) for r in rectangles]
    for r in rects:r.validate()
    violations=[]
    def add(rule, names, measured, limit):
        violations.append({"rule":rule,"objects":names,"measured_nm":float(measured),"limit_nm":float(limit)})
    for r in rects:
        if r.layer.startswith("ACTIVE") and min(r.width,r.height)<rules["min_sheet_width"]:
            add("MIN_ACTIVE_WIDTH",[r.name],min(r.width,r.height),rules["min_sheet_width"])
        if r.layer=="GATE" and r.width<rules["min_gate_length"]:
            add("MIN_GATE_LENGTH",[r.name],r.width,rules["min_gate_length"])
        if r.layer.startswith("CONTACT") and min(r.width,r.height)<rules["min_contact_width"]:
            add("MIN_CONTACT_WIDTH",[r.name],min(r.width,r.height),rules["min_contact_width"])
    for i,a in enumerate(rects):
        for b in rects[i+1:]:
            if a.layer==b.layer and a.layer in ("GATE","CONTACT_N","CONTACT_P"):
                spacing=a.spacing(b)
                if a.overlaps(b) or spacing<rules.get("min_contact_spacing",0):
                    add("SAME_LAYER_SPACING",[a.name,b.name],spacing,rules.get("min_contact_spacing",0))
    return {"passed":not violations,"violation_count":len(violations),"violations":violations}
