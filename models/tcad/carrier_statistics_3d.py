"""Grid-shaped Boltzmann carrier statistics, SI number density."""
import numpy as np
Q=1.602176634e-19; KB=1.380649e-23
def carriers_3d(phi_v,ni_m3,temperature_k,reference_v=0.0):
    phi=np.asarray(phi_v,float)
    if temperature_k<=0 or ni_m3<=0: raise ValueError("ni and temperature must be positive")
    u=np.clip(Q*(phi-reference_v)/(KB*temperature_k),-80,80)
    return float(ni_m3)*np.exp(u),float(ni_m3)*np.exp(-u)
