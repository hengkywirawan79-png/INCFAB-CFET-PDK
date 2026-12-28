"""N/P tier vertical and lateral alignment checks."""
def tier_alignment(n_bounds,p_bounds,max_dx_nm,max_dy_nm,max_dz_nm):
    def center(b): return tuple((float(b[k][0])+float(b[k][1]))/2 for k in ("x","y","z"))
    cn,cp=center(n_bounds),center(p_bounds)
    delta=tuple(cp[i]-cn[i] for i in range(3))
    limits=(max_dx_nm,max_dy_nm,max_dz_nm)
    if any(v<0 for v in limits): raise ValueError("alignment tolerances must be nonnegative")
    checks=[abs(delta[i])<=limits[i] for i in range(3)]
    return {"delta_nm":{"dx":delta[0],"dy":delta[1],"dz":delta[2]},
      "axis_pass":{"x":checks[0],"y":checks[1],"z":checks[2]},"pass":all(checks)}
def tier_gap(lower_zmax_nm,upper_zmin_nm):
    return float(upper_zmin_nm)-float(lower_zmax_nm)
