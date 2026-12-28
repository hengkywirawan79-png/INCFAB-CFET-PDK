"""Reduced-order electrostatic coupling approximations for stacked CFETs.

Not a Poisson solver. Coefficients require extraction from calibrated 3-D TCAD.
SI units throughout.
"""
from dataclasses import dataclass
from math import exp

@dataclass(frozen=True)
class ElectrostaticGeometry:
    gate_oxide_m: float
    interlayer_gap_m: float
    channel_length_m: float
    dielectric_k: float = 3.9

    def validate(self):
        if min(self.gate_oxide_m, self.interlayer_gap_m,
               self.channel_length_m, self.dielectric_k) <= 0:
            raise ValueError("All electrostatic geometry values must be positive")

def screening_length_m(g: ElectrostaticGeometry):
    g.validate()
    # Reduced-order scale only; geometry factor is not universal.
    return (g.gate_oxide_m * g.channel_length_m) ** 0.5

def coupling_factor(g: ElectrostaticGeometry, calibration_scale=1.0):
    g.validate()
    if calibration_scale < 0:
        raise ValueError("calibration_scale must be non-negative")
    lam = screening_length_m(g)
    return min(1.0, calibration_scale * exp(-g.interlayer_gap_m / lam))

def effective_gate_voltage(vg, v_other, g, calibration_scale=1.0):
    k = coupling_factor(g, calibration_scale)
    return vg + k * v_other
