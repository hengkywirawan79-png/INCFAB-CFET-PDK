"""Axis-aligned 3-D bounding-box clearance screen for N/P tier regions."""
def clearance(a,b):
    gaps=[]
    for axis in ("x","y","z"):
        alo,ahi=map(float,a["bounds_nm"][axis]); blo,bhi=map(float,b["bounds_nm"][axis])
        gaps.append(max(blo-ahi,alo-bhi,0.0))
    # Euclidean separation between disjoint boxes; zero if boxes overlap in all axes.
    return sum(g*g for g in gaps)**0.5

def check_intertier(n_region,p_region,minimum_nm):
    if minimum_nm<0: raise ValueError("minimum_nm must be nonnegative")
    value=clearance(n_region,p_region)
    return {"clearance_nm":value,"minimum_nm":minimum_nm,"passed":value>=minimum_nm,
            "qualification":"axis_aligned_box_screen_not_dielectric_field_analysis"}
