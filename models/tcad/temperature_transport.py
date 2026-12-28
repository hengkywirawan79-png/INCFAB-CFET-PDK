"""Temperature-dependent mobility and threshold-shift helpers."""
def mobility_temperature(mu_ref_m2_vs, temperature_k, reference_temperature_k=300.0, exponent=1.5):
    if min(mu_ref_m2_vs,temperature_k,reference_temperature_k,exponent)<=0:
        raise ValueError("mobility and temperatures must be positive")
    return mu_ref_m2_vs*(reference_temperature_k/temperature_k)**exponent

def threshold_temperature_shift(temp_k, reference_temp_k=300.0, coefficient_v_k=-1.5e-3):
    if temp_k<=0 or reference_temp_k<=0: raise ValueError("temperatures must be positive")
    return coefficient_v_k*(temp_k-reference_temp_k)
