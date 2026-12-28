"""Basic 1-D continuity diagnostics; inputs are conventional SI quantities."""
import numpy as np

def continuity_residual(x_m, current_density_a_m2, generation_m3_s, recombination_m3_s):
    x=np.asarray(x_m,float); j=np.asarray(current_density_a_m2,float)
    g=np.asarray(generation_m3_s,float); r=np.asarray(recombination_m3_s,float)
    if any(a.shape!=x.shape for a in (j,g,r)) or len(x)<2 or np.any(np.diff(x)<=0):
        raise ValueError("all arrays must match a strictly increasing grid")
    q=1.602176634e-19
    dj=np.gradient(j,x)
    return dj-q*(g-r)

def charge_balance_error(electron_c, hole_c, fixed_charge_c):
    return float(np.sum(np.asarray(electron_c)+np.asarray(hole_c)+np.asarray(fixed_charge_c)))
