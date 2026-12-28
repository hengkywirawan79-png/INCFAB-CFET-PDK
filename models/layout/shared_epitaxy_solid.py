"""Simplified shared source/drain epitaxy bounding envelope."""
def shared_epitaxy_envelope(name,channel_x_nm,y_bounds_nm,z_bounds_nm,extension_nm):
    x0,x1=map(float,channel_x_nm); y0,y1=map(float,y_bounds_nm); z0,z1=map(float,z_bounds_nm); ext=float(extension_nm)
    if x1<=x0 or y1<=y0 or z1<=z0 or ext<=0: raise ValueError("invalid bounds or extension")
    return {"name":str(name),"kind":"shared_epitaxy_envelope","bounds_nm":{"x":[x0-ext,x1+ext],"y":[y0,y1],"z":[z0,z1]},
      "extension_nm":ext,"material":"epitaxy_material_unassigned","status":"bounding_envelope_not_growth_simulation"}
