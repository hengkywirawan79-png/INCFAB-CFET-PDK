"""Phenomenological leakage terms for sensitivity studies only."""
from math import exp

def subthreshold_current_a(vgs, vds, vth, nvt_v, i0_a):
    if nvt_v <= 0 or i0_a < 0:
        raise ValueError("nvt_v must be positive and i0_a non-negative")
    x = max(-100.0, min(100.0, (vgs-vth)/nvt_v))
    drain_factor = 1.0-exp(-abs(vds)/nvt_v)
    return i0_a*exp(x)*drain_factor

def gidl_current_a(vgd, field_scale_v, prefactor_a):
    """Toy exponential field proxy; requires calibration and polarity handling."""
    if field_scale_v <= 0 or prefactor_a < 0:
        raise ValueError("field_scale_v must be positive; prefactor non-negative")
    field_proxy = max(0.0, abs(vgd)-field_scale_v)
    return prefactor_a*field_proxy*field_proxy
