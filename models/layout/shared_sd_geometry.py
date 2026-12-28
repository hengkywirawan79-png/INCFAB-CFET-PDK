"""Shared source/drain region envelope for a stacked nanosheet tier."""
def shared_source_drain(sheet_count,sheet_width_nm,sheet_thickness_nm,vertical_pitch_nm,
                        sd_length_nm,center_z_nm=0.0):
    if sheet_count<1 or min(sheet_width_nm,sheet_thickness_nm,vertical_pitch_nm,sd_length_nm)<=0:
        raise ValueError("invalid shared S/D dimensions")
    z=[center_z_nm+(i-(sheet_count-1)/2)*vertical_pitch_nm for i in range(sheet_count)]
    zmin=min(z)-sheet_thickness_nm/2; zmax=max(z)+sheet_thickness_nm/2
    return {"kind":"shared_epitaxy_envelope","sheet_count":int(sheet_count),
      "x_extent_nm":[0.0,float(sd_length_nm)],"y_extent_nm":[-sheet_width_nm/2,sheet_width_nm/2],
      "z_extent_nm":[zmin,zmax],"sheet_center_z_nm":z,
      "note":"bounding envelope only; epitaxial faceting and merged semiconductor topology not solved"}
