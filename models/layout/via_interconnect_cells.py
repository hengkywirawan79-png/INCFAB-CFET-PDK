"""Abstract via and interconnect geometry constructors."""
def via_cell(width_nm=4.0,height_nm=4.0):
    if width_nm<=0 or height_nm<=0: raise ValueError("dimensions must be positive")
    return {"name":"CFET_VIA","rectangles":[{"layer":"VIA","x1":0.0,"y1":0.0,"x2":float(width_nm),"y2":float(height_nm),"name":"via"}],"mask_ready":False}
def interconnect_cell(length_nm=20.0,width_nm=5.0,layer="M1"):
    if length_nm<=0 or width_nm<=0: raise ValueError("dimensions must be positive")
    return {"name":"CFET_INTERCONNECT","rectangles":[{"layer":layer,"x1":0.0,"y1":0.0,"x2":float(length_nm),"y2":float(width_nm),"name":"wire"}],"mask_ready":False}
