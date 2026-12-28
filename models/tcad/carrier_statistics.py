"""Non-degenerate Boltzmann carrier statistics (not Fermi-Dirac TCAD)."""
import numpy as np
Q = 1.602176634e-19
KB_EV = 8.617333262e-5

def boltzmann_carriers(phi_v, intrinsic_cm3, temperature_k, intrinsic_level_v=0.0):
    if temperature_k <= 0 or intrinsic_cm3 <= 0:
        raise ValueError("temperature and intrinsic concentration must be positive")
    u = np.clip(Q*(np.asarray(phi_v)-intrinsic_level_v)/(KB_EV*Q*temperature_k), -80, 80)
    ni = float(intrinsic_cm3)
    n = ni*np.exp(u); p = ni*np.exp(-u)
    return n, p
