"""2-D polygon validation and geometric utilities; coordinates in nm."""
def signed_area(points):
    return 0.5*sum(points[i][0]*points[(i+1)%len(points)][1]-points[(i+1)%len(points)][0]*points[i][1] for i in range(len(points)))
def validate_polygon(points):
    pts=[(float(p[0]),float(p[1])) for p in points]
    if len(pts)>1 and pts[0]==pts[-1]: pts=pts[:-1]
    if len(pts)<3: raise ValueError("polygon needs at least three distinct vertices")
    if len(set(pts))<3: raise ValueError("polygon needs three distinct vertices")
    if abs(signed_area(pts))<1e-12: raise ValueError("polygon area must be nonzero")
    return pts
def polygon_bbox(points):
    pts=validate_polygon(points)
    return (min(p[0] for p in pts),min(p[1] for p in pts),max(p[0] for p in pts),max(p[1] for p in pts))
def polygon_to_gds_xy(points,dbu_nm=1.0):
    if dbu_nm<=0: raise ValueError("dbu_nm must be positive")
    pts=validate_polygon(points)
    coords=[(round(x/dbu_nm),round(y/dbu_nm)) for x,y in pts]
    if coords[0]!=coords[-1]: coords.append(coords[0])
    flat=[v for p in coords for v in p]
    if any(v<-(2**31) or v>2**31-1 for v in flat): raise ValueError("GDS coordinate overflow")
    return flat
