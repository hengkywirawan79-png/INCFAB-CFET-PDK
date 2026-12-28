"""First-order parallel-plate layout capacitance estimate; not field-solver extraction."""
EPS0_F_PER_M=8.8541878128e-12

def parallel_plate_capacitance(area_nm2,spacing_nm,relative_permittivity):
    if area_nm2<=0 or spacing_nm<=0 or relative_permittivity<=0: raise ValueError("inputs must be positive")
    area_m2=area_nm2*1e-18; spacing_m=spacing_nm*1e-9
    cap_f=EPS0_F_PER_M*relative_permittivity*area_m2/spacing_m
    return {"capacitance_f":cap_f,"capacitance_ff":cap_f*1e15,
            "method":"parallel_plate_only","fringing_included":False,"calibrated":False}
