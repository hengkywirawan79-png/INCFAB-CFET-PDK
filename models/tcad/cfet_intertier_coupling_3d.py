"""First-order N/P tier electrostatic coupling and dielectric face flux."""
import numpy as np
EPS0=8.8541878128e-12
def intertier_capacitance_f_m2(epsilon_r,dielectric_thickness_m):
    if epsilon_r<=0 or dielectric_thickness_m<=0: raise ValueError("permittivity and thickness must be positive")
    return EPS0*epsilon_r/dielectric_thickness_m
def coupled_tier_charge_c_m2(phi_n_v,phi_p_v,capacitance_f_m2):
    if capacitance_f_m2<0: raise ValueError("capacitance cannot be negative")
    delta=np.asarray(phi_n_v,float)-np.asarray(phi_p_v,float)
    q=capacitance_f_m2*delta
    return {"q_n_c_m2":-q,"q_p_c_m2":q,"energy_j_m2":0.5*capacitance_f_m2*delta**2}
def dielectric_displacement_c_m2(epsilon_r,field_v_m):
    if np.any(np.asarray(epsilon_r)<=0): raise ValueError("relative permittivity must be positive")
    return EPS0*np.asarray(epsilon_r)*np.asarray(field_v_m)
