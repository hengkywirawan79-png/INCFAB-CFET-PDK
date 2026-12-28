"""Interface-trap occupancy and sheet-charge calculation.

Energy values are eV; density is cm^-2; returned sheet charge is C/m^2.
"""
import numpy as np
Q=1.602176634e-19
KB_EV=8.617333262e-5

def occupancy(fermi_level_ev, trap_energy_ev, temperature_k, donor_like=False):
    if temperature_k<=0: raise ValueError("temperature must be positive")
    z=np.clip((np.asarray(trap_energy_ev,float)-fermi_level_ev)/(KB_EV*temperature_k),-700,700)
    f=1/(1+np.exp(z))
    return 1-f if donor_like else f

def trap_sheet_charge_c_m2(density_cm2, occupied_fraction, charge_state=-1):
    d=np.asarray(density_cm2,float); f=np.asarray(occupied_fraction,float)
    if np.any(d<0) or np.any((f<0)|(f>1)) or charge_state not in (-1,1):
        raise ValueError("invalid trap density, occupancy or charge state")
    return charge_state*Q*1e4*d*f
