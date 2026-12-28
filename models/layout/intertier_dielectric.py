"""Inter-tier dielectric spacer geometry and clearance checks."""
def dielectric_slab(x_extent_nm,y_extent_nm,z_bottom_nm,thickness_nm):
    if x_extent_nm<=0 or y_extent_nm<=0 or thickness_nm<=0: raise ValueError("positive dimensions required")
    return {"layer":"INTERTIER_DIELECTRIC","x1_nm":0.0,"x2_nm":float(x_extent_nm),
      "y1_nm":-float(y_extent_nm)/2,"y2_nm":float(y_extent_nm)/2,
      "z1_nm":float(z_bottom_nm),"z2_nm":float(z_bottom_nm+thickness_nm)}
def check_vertical_clearance(lower_zmax_nm,upper_zmin_nm,min_clearance_nm):
    gap=float(upper_zmin_nm)-float(lower_zmax_nm)
    return {"gap_nm":gap,"minimum_nm":float(min_clearance_nm),"pass":gap>=min_clearance_nm}
