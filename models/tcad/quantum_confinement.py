"""Infinite-square-well first-subband energy estimate.

Thickness in metres, effective mass as a multiple of free-electron mass.
This is a crude confinement estimate, not a self-consistent quantum solver.
"""
import numpy as np
HBAR=1.054571817e-34
M0=9.1093837015e-31
Q=1.602176634e-19

def infinite_well_energy_ev(thickness_m, effective_mass_ratio):
    t=np.asarray(thickness_m,float)
    if np.any(t<=0) or effective_mass_ratio<=0: raise ValueError("thickness and effective mass must be positive")
    out=(HBAR**2*np.pi**2)/(2*effective_mass_ratio*M0*t**2*Q)
    return float(out) if out.ndim==0 else out
