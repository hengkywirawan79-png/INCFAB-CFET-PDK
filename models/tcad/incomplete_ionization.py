"""Single-level incomplete dopant ionization approximation.

Fermi level is referenced to the relevant band edge: Ec for donors (0 eV),
Ev for acceptors (0 eV). Activation energy is the level distance from that edge.
"""
import numpy as np
KB_EV=8.617333262e-5

def ionized_dopants(total_cm3, activation_ev, temperature_k, degeneracy=2.0,
                    fermi_level_ev=0.0, donor=True):
    total=np.asarray(total_cm3,float)
    if np.any(total<0) or activation_ev<0 or temperature_k<=0 or degeneracy<=0:
        raise ValueError("invalid dopant parameters")
    if donor:
        exponent=(fermi_level_ev+activation_ev)/(KB_EV*temperature_k)
    else:
        exponent=(activation_ev-fermi_level_ev)/(KB_EV*temperature_k)
    fraction=1.0/(1.0+degeneracy*np.exp(np.clip(exponent,-700,700)))
    out=total*fraction
    return float(out) if out.ndim==0 else out
