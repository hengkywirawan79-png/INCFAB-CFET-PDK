"""Tier-aware CFET coordinate transforms; z is retained in the model, not GDS."""
def transform_point(point,translation=(0,0,0),rotation_deg=0.0):
    import math
    if len(point)!=3 or len(translation)!=3: raise ValueError("3D point and translation required")
    x,y,z=map(float,point); tx,ty,tz=map(float,translation); a=math.radians(rotation_deg)
    return (x*math.cos(a)-y*math.sin(a)+tx,x*math.sin(a)+y*math.cos(a)+ty,z+tz)
def place_tiers(n_geometry,p_geometry,n_origin=(0,0,0),p_origin=(0,0,0),p_rotation_deg=0.0):
    def place(items,origin,angle):
        out=[]
        for item in items:
            q=dict(item); q["vertices_3d"]=[transform_point(v,origin,angle) for v in item["vertices_3d"]]
            out.append(q)
        return out
    return {"n_tier":place(n_geometry,n_origin,0.0),"p_tier":place(p_geometry,p_origin,p_rotation_deg),
            "coordinate_units":"nm","z_axis":"vertical"}
