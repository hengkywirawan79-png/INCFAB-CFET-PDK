"""First-order temperature scaling helpers; coefficients require calibration."""

def threshold_at_temperature(vth_ref_v, temp_k, reference_temp_k=300.0,
                             coefficient_v_per_k=-1e-3):
    if temp_k <= 0 or reference_temp_k <= 0:
        raise ValueError("Temperatures must be positive kelvin")
    return vth_ref_v + coefficient_v_per_k*(temp_k-reference_temp_k)

def mobility_factor(temp_k, reference_temp_k=300.0, exponent=1.5):
    if temp_k <= 0 or reference_temp_k <= 0 or exponent < 0:
        raise ValueError("Invalid temperature or exponent")
    return (reference_temp_k/temp_k)**exponent
