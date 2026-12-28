"""Statistical nanosheet thickness variation sampler."""
import numpy as np
def sample_thickness(nominal_nm, sigma_nm, count=1000, seed=None, lower_nm=0.1):
    if nominal_nm<=0 or sigma_nm<0 or count<1 or lower_nm<=0:
        raise ValueError("invalid thickness distribution parameters")
    rng=np.random.default_rng(seed)
    values=rng.normal(nominal_nm,sigma_nm,int(count))
    return np.maximum(values,lower_nm)
def summarize(values_nm):
    x=np.asarray(values_nm,float)
    if x.size==0 or np.any(x<=0): raise ValueError("thickness samples must be positive")
    return {"mean_nm":float(np.mean(x)),"sigma_nm":float(np.std(x,ddof=1)) if x.size>1 else 0.0,
            "min_nm":float(np.min(x)),"max_nm":float(np.max(x))}
