"""Lumped inter-tier N/P parasitic capacitance and displacement current."""
EPS0=8.8541878128e-12
def parallel_plate_capacitance(area_m2,dielectric_k,separation_m):
    if min(area_m2,dielectric_k,separation_m)<=0: raise ValueError("area, dielectric constant and separation must be positive")
    return EPS0*dielectric_k*area_m2/separation_m
def intertier_charge_current(capacitance_f,vn_v,vp_v,dvn_v_s,dvp_v_s):
    if capacitance_f<0: raise ValueError("capacitance cannot be negative")
    delta=float(vn_v)-float(vp_v); rate=float(dvn_v_s)-float(dvp_v_s)
    q=capacitance_f*delta; current=capacitance_f*rate
    return {"charge_n_c":q,"charge_p_c":-q,"current_n_a":current,"current_p_a":-current}
