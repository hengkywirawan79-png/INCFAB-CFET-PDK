"""Temperature-dependent semiconductor material parameter helpers."""
import numpy as np

def silicon_bandgap_ev(temperature_k):
    t=np.asarray(temperature_k,float)
    if np.any(t<=0): raise ValueError("temperature must be positive")
    out=1.17-(4.73e-4*t*t)/(t+636.0)
    return float(out) if out.ndim==0 else out

def intrinsic_concentration_cm3(temperature_k, ni_300=1.0e10, eg_300_ev=1.124):
    t=np.asarray(temperature_k,float)
    if np.any(t<=0) or ni_300<=0: raise ValueError("invalid temperature or reference concentration")
    eg=silicon_bandgap_ev(t)
    k=8.617333262e-5
    out=ni_300*(t/300.0)**1.5*np.exp(-eg/(2*k*t)+eg_300_ev/(2*k*300.0))
    return float(out) if out.ndim==0 else out
