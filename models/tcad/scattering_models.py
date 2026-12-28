"""Phenomenological surface-roughness and phonon mobility terms.

Parameters are fit coefficients; these expressions are not universal material laws.
"""
import numpy as np

def surface_roughness_mobility(field_v_m, coefficient, exponent=2.0):
    e=np.abs(np.asarray(field_v_m,float))
    if coefficient<=0 or exponent<=0: raise ValueError("coefficients must be positive")
    out=coefficient/np.maximum(e,1.0)**exponent
    return float(out) if out.ndim==0 else out

def phonon_limited_mobility(temperature_k, mu_ref, reference_temperature_k=300.0, exponent=1.5):
    if min(temperature_k,mu_ref,reference_temperature_k,exponent)<=0:
        raise ValueError("temperature and mobility parameters must be positive")
    return mu_ref*(reference_temperature_k/temperature_k)**exponent
