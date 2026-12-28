"""Coupled N/P tier operating-point wrapper with optional electrostatic cross-coupling.

Tier solvers are user-supplied callbacks. Coupling is represented by a
lumped capacitance term; this is not a full shared-mesh multi-region solve.
"""
def solve_cfet_np_operating_point(n_solver,p_solver,vg_n,vd_n,vg_p,vd_p,
                                  intertier_capacitance_f=0.0,max_iterations=50,tolerance=1e-6):
    if intertier_capacitance_f<0 or max_iterations<1 or tolerance<=0: raise ValueError("invalid coupling or iteration controls")
    n=n_solver(float(vg_n),float(vd_n),0.0); p=p_solver(float(vg_p),float(vd_p),0.0)
    for it in range(1,max_iterations+1):
        vn=float(n.get("surface_potential_v",0.0)); vp=float(p.get("surface_potential_v",0.0))
        q=intertier_capacitance_f*(vn-vp)
        nn=n_solver(float(vg_n),float(vd_n),-q); pp=p_solver(float(vg_p),float(vd_p),q)
        err=max(abs(float(nn.get("surface_potential_v",0))-vn),abs(float(pp.get("surface_potential_v",0))-vp))
        n,p=nn,pp
        if err<tolerance: return {"n_tier":n,"p_tier":p,"intertier_charge_c":q,"converged":True,"iterations":it}
    return {"n_tier":n,"p_tier":p,"intertier_charge_c":q,"converged":False,"iterations":max_iterations}
