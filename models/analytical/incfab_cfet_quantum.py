"""First-order quantum confinement voltage correction.

This is a sensitivity-study placeholder, not a Schrödinger-Poisson solution.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class QuantumParameters:
    confinement_coefficient_v_m2: float
    effective_channel_thickness_m: float

    def validate(self):
        if self.confinement_coefficient_v_m2 < 0 or self.effective_channel_thickness_m <= 0:
            raise ValueError("Invalid quantum correction parameters")

def threshold_shift_v(p: QuantumParameters):
    p.validate()
    return p.confinement_coefficient_v_m2 / (p.effective_channel_thickness_m ** 2)

def corrected_threshold_v(classical_threshold_v, p: QuantumParameters):
    return classical_threshold_v + threshold_shift_v(p)
