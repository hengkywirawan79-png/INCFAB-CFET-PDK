"""Empirical bandgap-narrowing placeholder for heavily doped silicon.

The coefficient is a user-supplied calibration parameter, not a universal constant.
"""
import numpy as np

def bandgap_narrowing_ev(doping_cm3, coefficient_ev=0.01, reference_cm3=1e17):
    n=np.asarray(doping_cm3,dtype=float)
    if np.any(n<0) or coefficient_ev<0 or reference_cm3<=0:
        raise ValueError("invalid doping or model coefficients")
    out=coefficient_ev*np.log1p(n/reference_cm3)
    return float(out) if out.ndim==0 else out
