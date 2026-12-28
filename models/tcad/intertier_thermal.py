"""Two-node steady-state thermal network for stacked N/P tiers."""
import numpy as np

def solve_two_tier_temperature(power_n_w, power_p_w, ambient_k,
                               r_n_ambient_k_w, r_p_ambient_k_w,
                               r_intertier_k_w):
    if min(r_n_ambient_k_w,r_p_ambient_k_w,r_intertier_k_w)<=0:
        raise ValueError("thermal resistances must be positive")
    # Conductance matrix times temperature rise equals tier power.
    gn=1/r_n_ambient_k_w; gp=1/r_p_ambient_k_w; gi=1/r_intertier_k_w
    a=np.array([[gn+gi,-gi],[-gi,gp+gi]],float)
    rise=np.linalg.solve(a,np.array([power_n_w,power_p_w],float))
    return {"n_tier_temperature_k":float(ambient_k+rise[0]),
            "p_tier_temperature_k":float(ambient_k+rise[1]),
            "n_tier_rise_k":float(rise[0]),"p_tier_rise_k":float(rise[1])}
