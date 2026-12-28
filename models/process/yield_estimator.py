"""Simple parametric yield estimator from pass/fail sample outcomes."""
import numpy as np
def estimate_yield(pass_flags, confidence_z=1.96):
    x=np.asarray(pass_flags,dtype=bool)
    if x.size==0 or confidence_z<=0: raise ValueError("samples required and confidence_z positive")
    n=x.size; p=float(x.mean())
    # Wilson score interval
    z=confidence_z; den=1+z*z/n
    center=(p+z*z/(2*n))/den
    half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return {"sample_count":int(n),"yield_fraction":p,
            "wilson_low":max(0.0,float(center-half)),
            "wilson_high":min(1.0,float(center+half))}
