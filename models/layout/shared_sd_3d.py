"""Shared source/drain epitaxy envelopes spanning tier nanosheets."""
def shared_sd_region(name,side,sheet_bounds,extension_nm,faceting_margin_nm=0.0):
    if side not in ("source","drain"): raise ValueError("side must be source or drain")
    if not sheet_bounds or extension_nm<=0 or faceting_margin_nm<0: raise ValueError("invalid S/D inputs")
    for b in sheet_bounds:
        if any(b[k][1]<=b[k][0] for k in ("x","y","z")): raise ValueError("invalid sheet bounds")
    x0=min(b["x"][0] for b in sheet_bounds); x1=max(b["x"][1] for b in sheet_bounds)
    y0=min(b["y"][0] for b in sheet_bounds); y1=max(b["y"][1] for b in sheet_bounds)
    z0=min(b["z"][0] for b in sheet_bounds); z1=max(b["z"][1] for b in sheet_bounds)
    if side=="source": x0-=extension_nm
    else: x1+=extension_nm
    return {"name":name,"kind":"shared_sd_epitaxy_envelope","side":side,
      "bounds_nm":{"x":[x0-faceting_margin_nm,x1+faceting_margin_nm],
                   "y":[y0-faceting_margin_nm,y1+faceting_margin_nm],
                   "z":[z0-faceting_margin_nm,z1+faceting_margin_nm]},
      "sheet_count":len(sheet_bounds),"topology":"bounding-envelope-only"}
