"""Polygonal cross-section representation for gate-all-around nanosheets."""
def rectangular_sheet(width_nm,thickness_nm,z_center_nm=0.0):
    if min(width_nm,thickness_nm)<=0: raise ValueError("sheet dimensions must be positive")
    x=width_nm/2; z=z_center_nm; t=thickness_nm/2
    return [( -x,z-t),(x,z-t),(x,z+t),(-x,z+t)]
def gate_wrap_envelope(width_nm,thickness_nm,dielectric_nm,metal_nm,z_center_nm=0.0):
    if min(width_nm,thickness_nm,dielectric_nm,metal_nm)<=0: raise ValueError("all dimensions must be positive")
    outer_w=width_nm+2*(dielectric_nm+metal_nm)
    outer_t=thickness_nm+2*(dielectric_nm+metal_nm)
    inner=rectangular_sheet(width_nm,thickness_nm,z_center_nm)
    outer=rectangular_sheet(outer_w,outer_t,z_center_nm)
    return {"channel_cross_section":inner,"outer_gate_envelope":outer,
            "dielectric_thickness_nm":float(dielectric_nm),"metal_thickness_nm":float(metal_nm),
            "geometry_note":"rectangular envelope approximation; not conformal process geometry"}
