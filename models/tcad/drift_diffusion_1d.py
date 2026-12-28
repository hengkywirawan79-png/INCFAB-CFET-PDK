"""First-order 1-D drift-diffusion flux helpers; SI internally."""
import numpy as np
Q = 1.602176634e-19

def einstein_diffusion(mobility_m2_vs, temperature_k):
    if mobility_m2_vs < 0 or temperature_k <= 0: raise ValueError("invalid mobility or temperature")
    return mobility_m2_vs * 8.617333262e-5 * temperature_k

def particle_flux_1d(x_m, density_m3, field_v_m, mobility_m2_vs, diffusion_m2_s, carrier_sign=-1):
    x=np.asarray(x_m,float); c=np.asarray(density_m3,float); e=np.asarray(field_v_m,float)
    if x.shape != c.shape or x.shape != e.shape or len(x)<2 or np.any(np.diff(x)<=0):
        raise ValueError("x, density and field must be equal-length increasing-grid arrays")
    if np.any(c<0) or mobility_m2_vs<0 or diffusion_m2_s<0 or carrier_sign not in (-1,1):
        raise ValueError("invalid transport parameter")
    dc=np.diff(c)/np.diff(x); em=(e[:-1]+e[1:])/2; cm=(c[:-1]+c[1:])/2
    return carrier_sign*mobility_m2_vs*cm*em-diffusion_m2_s*dc
