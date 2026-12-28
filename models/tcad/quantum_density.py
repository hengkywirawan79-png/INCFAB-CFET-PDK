"""Approximate 2-D subband sheet populations for supplied subband energies.

Uses non-degenerate Boltzmann occupation. Not a full Fermi-Dirac carrier solver.
"""
import numpy as np
Q=1.602176634e-19
KB_EV=8.617333262e-5
M0=9.1093837015e-31
HBAR=1.054571817e-34

def boltzmann_subband_sheet_density(energies_ev, fermi_level_ev, temperature_k,
                                    in_plane_mass_ratio, degeneracy=2.0):
    e=np.asarray(energies_ev,float)
    if e.ndim!=1 or e.size==0 or temperature_k<=0 or in_plane_mass_ratio<=0 or degeneracy<=0:
        raise ValueError("invalid subband or material parameters")
    kt=KB_EV*temperature_k
    pref=degeneracy*in_plane_mass_ratio*M0*Q*temperature_k/(2*np.pi*HBAR**2)
    # Convert m^-2 to cm^-2.
    out=pref*np.exp(np.clip((fermi_level_ev-e)/kt,-700,100))/1e4
    return out
