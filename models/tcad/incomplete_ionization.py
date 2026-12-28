"""Single-level incomplete dopant ionization approximation."""
import numpy as np
KB_EV=8.617333262e-5

def ionized_dopants(total_cm3, activation_ev, temperature_k, degeneracy=2.0,
                    fermi_level_ev=0.0, level_ev=0.0, donor=True):
    total=np.asarray(total_cm3,float)
    if np.any(total<0) or activation_ev<0 or temperature_k<=0 or degeneracy<=0:
        raise ValueError("invalid dopant parameters")
    sign=1.0 if donor else -1.0
    exponent=np.clip((level_ev-fermi_level_ev)/(KB_EV*temperature_k),-700,700)
    fraction=1.0/(1.0+degeneracy*np.exp(sign*exponent))
    out=total*fraction
    return float(out) if out.ndim==0 else out
