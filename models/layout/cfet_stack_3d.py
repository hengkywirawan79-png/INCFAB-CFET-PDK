"""Parameterized 3D CFET nanosheet stack as axis-aligned region records."""
def build_stack(sheet_count=3,sheet_width_nm=8.0,sheet_thickness_nm=4.0,
                sheet_length_nm=30.0,vertical_pitch_nm=10.0,
                n_center_z_nm=0.0,p_center_z_nm=30.0):
    if not isinstance(sheet_count,int) or sheet_count<1: raise ValueError("sheet_count must be positive integer")
    if min(sheet_width_nm,sheet_thickness_nm,sheet_length_nm,vertical_pitch_nm)<=0:
        raise ValueError("sheet dimensions and pitch must be positive")
    def tier(kind,center):
        regions=[]
        for i in range(sheet_count):
            z=center+(i-(sheet_count-1)/2)*vertical_pitch_nm
            regions.append({"name":f"{kind}_SHEET_{i+1}","layer":f"ACTIVE_{kind}",
              "bounds_nm":{"x":[0.0,float(sheet_length_nm)],"y":[-sheet_width_nm/2,sheet_width_nm/2],
                           "z":[z-sheet_thickness_nm/2,z+sheet_thickness_nm/2]}})
        return regions
    n=tier("N",n_center_z_nm); p=tier("P",p_center_z_nm)
    return {"units":"nm","n_tier":n,"p_tier":p,"sheet_count_per_tier":sheet_count,
      "model_type":"axis_aligned_box_regions","mask_ready":False}
