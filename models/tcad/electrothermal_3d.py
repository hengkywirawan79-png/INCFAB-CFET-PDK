"""Lumped grid-cell electrothermal source and steady thermal update helper."""
import numpy as np
def joule_power_density_w_m3(electric_field_v_m,current_density_a_m2):
    e=np.asarray(electric_field_v_m,float); j=np.asarray(current_density_a_m2,float)
    if e.shape!=j.shape or np.any(e<0) or np.any(j<0): raise ValueError("field/current magnitude arrays must match and be nonnegative")
    return e*j
def thermal_update_3d(temperature_k,power_w_m3,thermal_resistance_k_m3_w,ambient_k,damping=0.25):
    t=np.asarray(temperature_k,float); p=np.asarray(power_w_m3,float); r=np.asarray(thermal_resistance_k_m3_w,float)
    if t.shape!=p.shape or t.shape!=r.shape or np.any(t<=0) or np.any(p<0) or np.any(r<0) or ambient_k<=0 or not 0<damping<=1:
        raise ValueError("invalid thermal arrays or controls")
    target=ambient_k+p*r
    return t+damping*(target-t)
