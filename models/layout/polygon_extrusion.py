"""Extrude a validated 2-D polygon into a vertical prism (nm)."""
from models.layout.polygon import validate_polygon, signed_area
def extrude_polygon(name,points,z_min_nm,z_max_nm,layer=None,material=None):
    pts=validate_polygon(points); z0,z1=float(z_min_nm),float(z_max_nm)
    if z1<=z0: raise ValueError("z_max_nm must exceed z_min_nm")
    if signed_area(pts)<0: pts=list(reversed(pts))
    return {"name":str(name),"kind":"polygon_prism","vertices_xy_nm":[[float(x),float(y)] for x,y in pts],
      "bounds_nm":{"x":[min(p[0] for p in pts),max(p[0] for p in pts)],"y":[min(p[1] for p in pts),max(p[1] for p in pts)],"z":[z0,z1]},
      "layer":layer,"material":material,"geometry_status":"polygon_prism_not_booleaned"}
