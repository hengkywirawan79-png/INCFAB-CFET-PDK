"""Sample a rectangular wrap-around gate scaffold; not a deposition solution."""
def rectangular_sheet_gate_surface(x0,x1,y0,y1,z0,z1,radial_offset_nm,samples=16):
    x0,x1,y0,y1,z0,z1,d=map(float,(x0,x1,y0,y1,z0,z1,radial_offset_nm))
    if x1<=x0 or y1<=y0 or z1<=z0 or d<=0: raise ValueError("invalid sheet or offset dimensions")
    if not isinstance(samples,int) or samples<2: raise ValueError("samples must be integer >= 2")
    points=[]
    for i in range(samples+1):
        x=x0+(x1-x0)*i/samples
        points.extend([(x,y0-d,z0-d),(x,y1+d,z0-d),(x,y0-d,z1+d),(x,y1+d,z1+d)])
        y=y0+(y1-y0)*i/samples
        points.extend([(x0-d,y,z0-d),(x1+d,y,z0-d),(x0-d,y,z1+d),(x1+d,y,z1+d)])
    return {"kind":"sampled_rectangular_wrap_scaffold","points_nm":points,"offset_nm":d,
      "samples_per_axis":samples,"closed_surface_guaranteed":False,"status":"surface_scaffold_not_conformal_mesh"}
