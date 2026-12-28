"""N/P tier overlay measurement and tolerance check."""
def overlay_error(n_origin_nm, p_origin_nm):
    if len(n_origin_nm)!=2 or len(p_origin_nm)!=2: raise ValueError("origins must be x,y pairs")
    dx=float(p_origin_nm[0])-float(n_origin_nm[0]); dy=float(p_origin_nm[1])-float(n_origin_nm[1])
    return {"dx_nm":dx,"dy_nm":dy,"radial_nm":(dx*dx+dy*dy)**0.5}
def check_overlay(n_origin_nm,p_origin_nm,max_overlay_nm):
    if max_overlay_nm<0: raise ValueError("overlay limit must be nonnegative")
    result=overlay_error(n_origin_nm,p_origin_nm)
    return {**result,"pass":result["radial_nm"]<=max_overlay_nm}
