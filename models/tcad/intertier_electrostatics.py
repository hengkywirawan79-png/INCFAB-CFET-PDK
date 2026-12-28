"""Lumped N/P tier electrostatic coupling approximation."""
def coupled_tier_potentials(vn_external, vp_external, c_interlayer_f,
                            cn_ground_f, cp_ground_f, qn_c=0.0, qp_c=0.0):
    if min(c_interlayer_f,cn_ground_f,cp_ground_f)<0 or cn_ground_f+ c_interlayer_f==0 or cp_ground_f+c_interlayer_f==0:
        raise ValueError("capacitances must be nonnegative with nonzero tier totals")
    # Solve 2x2 nodal charge equations.
    import numpy as np
    a=np.array([[cn_ground_f+c_interlayer_f,-c_interlayer_f],
                [-c_interlayer_f,cp_ground_f+c_interlayer_f]],float)
    b=np.array([cn_ground_f*vn_external+qn_c,
                cp_ground_f*vp_external+qp_c],float)
    vn,vp=np.linalg.solve(a,b)
    return {"n_tier_potential_v":float(vn),"p_tier_potential_v":float(vp),
            "intertier_delta_v":float(vn-vp)}
