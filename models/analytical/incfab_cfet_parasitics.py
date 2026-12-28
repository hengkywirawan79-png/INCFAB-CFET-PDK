"""Lumped first-order parasitic capacitance estimates for stacked CFETs."""
from dataclasses import dataclass

EPS0 = 8.8541878128e-12

@dataclass(frozen=True)
class ParasiticGeometry:
    overlap_m2: float
    dielectric_gap_m: float
    dielectric_k: float
    fringe_factor: float = 1.0

    def validate(self):
        if min(self.overlap_m2, self.dielectric_gap_m, self.dielectric_k, self.fringe_factor) <= 0:
            raise ValueError("Parasitic geometry values must be positive")

def interdevice_capacitance_f(g: ParasiticGeometry):
    g.validate()
    return EPS0 * g.dielectric_k * g.overlap_m2 / g.dielectric_gap_m * g.fringe_factor

def gate_to_gate_capacitance_f(g: ParasiticGeometry):
    return interdevice_capacitance_f(g)

def source_drain_vertical_capacitance_f(overlap_m2, gap_m, dielectric_k):
    return interdevice_capacitance_f(ParasiticGeometry(overlap_m2, gap_m, dielectric_k))
