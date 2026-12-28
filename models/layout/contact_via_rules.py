"""Contact and via placement checks for abstract rectangles."""
def check_contact_via(contact_rect, via_rect, min_enclosure_nm, min_width_nm):
    for r in (contact_rect,via_rect):
        if r["x2"]<=r["x1"] or r["y2"]<=r["y1"]: raise ValueError("invalid rectangle")
    cw=contact_rect["x2"]-contact_rect["x1"]; ch=contact_rect["y2"]-contact_rect["y1"]
    vw=via_rect["x2"]-via_rect["x1"]; vh=via_rect["y2"]-via_rect["y1"]
    enclosure=min(via_rect["x1"]-contact_rect["x1"],contact_rect["x2"]-via_rect["x2"],
                  via_rect["y1"]-contact_rect["y1"],contact_rect["y2"]-via_rect["y2"])
    return {"contact_min_width_pass":min(cw,ch)>=min_width_nm,
            "via_enclosed":enclosure>=min_enclosure_nm,"minimum_enclosure_nm":float(enclosure)}
