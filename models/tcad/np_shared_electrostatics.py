"""Damped fixed-point coupling of N/P tier surface potentials and inter-tier charge."""
def solve_np_shared_electrostatics(n_solver,p_solver,vg_n,vd_n,vg_p,vd_p,
                                   capacitance_f,initial_n_v=0.0,initial_p_v=0.0,
                                   damping=0.5,tolerance=1e-7,max_iterations=100):
    if capacitance_f<0 or not 0<damping<=1 or tolerance<=0 or max_iterations<1:
        raise ValueError("invalid N/P coupling controls")
    vn,vp=float(initial_n_v),float(initial_p_v)
    for it in range(1,max_iterations+1):
        q=capacitance_f*(vn-vp)
        n=n_solver(float(vg_n),float(vd_n),-q); p=p_solver(float(vg_p),float(vd_p),q)
        vn_new=float(n["surface_potential_v"]); vp_new=float(p["surface_potential_v"])
        err=max(abs(vn_new-vn),abs(vp_new-vp))
        vn+=damping*(vn_new-vn); vp+=damping*(vp_new-vp)
        if err<tolerance:
            return {"n_tier":n,"p_tier":p,"n_surface_potential_v":vn,
                    "p_surface_potential_v":vp,"intertier_charge_c":q,
                    "converged":True,"iterations":it,"update_inf_v":err}
    return {"n_tier":n,"p_tier":p,"n_surface_potential_v":vn,
            "p_surface_potential_v":vp,"intertier_charge_c":q,
            "converged":False,"iterations":max_iterations,"update_inf_v":err}
