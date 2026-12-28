"""Phenomenological threshold interaction between stacked n/p devices."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ThresholdCoupling:
    delta_vtn_per_v: float = 0.0
    delta_vtp_per_v: float = 0.0
    max_abs_shift_v: float = 0.25

    def validate(self):
        if self.max_abs_shift_v <= 0:
            raise ValueError("max_abs_shift_v must be positive")

def coupled_thresholds(vtn, vtp_abs, v_other_p, v_other_n, c: ThresholdCoupling):
    c.validate()
    shift_n = max(-c.max_abs_shift_v, min(c.max_abs_shift_v, c.delta_vtn_per_v * v_other_p))
    shift_p = max(-c.max_abs_shift_v, min(c.max_abs_shift_v, c.delta_vtp_per_v * v_other_n))
    return vtn + shift_n, vtp_abs + shift_p
