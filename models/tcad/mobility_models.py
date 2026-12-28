"""Low-field doping-dependent mobility and Matthiessen combination."""
import numpy as np

def caughey_thomas_mobility(doping_cm3, mu_min, mu_max, n_ref_cm3, alpha):
    n=np.asarray(doping_cm3,float)
    if np.any(n<0) or min(mu_min,mu_max,n_ref_cm3,alpha)<=0 or mu_max<mu_min:
        raise ValueError("invalid mobility parameters")
    out=mu_min+(mu_max-mu_min)/(1+(n/n_ref_cm3)**alpha)
    return float(out) if out.ndim==0 else out

def matthiessen_mobility(*mobilities):
    vals=np.asarray(mobilities,float)
    if vals.size==0 or np.any(vals<=0): raise ValueError("mobilities must be positive")
    return float(1.0/np.sum(1.0/vals))
