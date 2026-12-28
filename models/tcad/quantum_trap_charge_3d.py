"""Reduced-order quantum and interface-trap charge source terms for 3-D grids."""
import numpy as np
Q=1.602176634e-19
def quantum_potential_correction_ev(density_m3,coefficient_ev_m2=1e-18,floor_m3=1e10):
    n=np.asarray(density_m3,float)
    if np.any(n<=0) or coefficient_ev_m2<0 or floor_m3<=0: raise ValueError("invalid density or correction parameters")
    # Density-gradient-inspired scalar proxy; not a Schrödinger solution.
    return coefficient_ev_m2*np.maximum(n,floor_m3)**(1/3)
def interface_trap_volume_charge_c_m3(sheet_density_m2,occupancy,interface_area_per_volume_m_inv,charge_state=-1):
    d=np.asarray(sheet_density_m2,float); f=np.asarray(occupancy,float); a=np.asarray(interface_area_per_volume_m_inv,float)
    if np.any(d<0) or np.any((f<0)|(f>1)) or np.any(a<0) or charge_state not in (-1,1): raise ValueError("invalid trap parameters")
    return charge_state*Q*d*f*a
