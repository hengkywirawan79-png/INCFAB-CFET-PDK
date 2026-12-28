"""First-order vertical CFET stack model.

Research model only: not calibrated, TCAD-validated, or foundry qualified.
The two FET channels are represented separately, with explicit electrostatic,
thermal, and parasitic-coupling terms. All voltages are SI volts, lengths metres,
capacitances farads, resistance ohms, current amperes, and temperature kelvin.
"""
from dataclasses import dataclass
from math import exp

@dataclass(frozen=True)
class StackGeometry:
    lch_m: float
    width_m: float
    n_thickness_m: float
    p_thickness_m: float
    interlayer_gap_m: float
    dielectric_k: float = 3.9
    overlap_area_m2: float = 1e-14

    def validate(self):
        vals = (self.lch_m, self.width_m, self.n_thickness_m,
                self.p_thickness_m, self.interlayer_gap_m,
                self.dielectric_k, self.overlap_area_m2)
        if any(v <= 0 for v in vals):
            raise ValueError("All geometry and dielectric inputs must be positive")

@dataclass(frozen=True)
class StackBias:
    vgn: float
    vdn: float
    vgp: float
    vdp: float
    temperature_k: float = 300.0

@dataclass(frozen=True)
class StackParameters:
    vth_n: float
    vth_p_abs: float
    beta_n_a_v2: float
    beta_p_a_v2: float
    coupling_n_from_p: float = 0.0
    coupling_p_from_n: float = 0.0
    thermal_resistance_k_w: float = 1e4
    mobility_temp_exponent: float = 1.5
    interconnect_resistance_ohm: float = 0.0

    def validate(self):
        if min(self.beta_n_a_v2, self.beta_p_a_v2,
               self.thermal_resistance_k_w) <= 0:
            raise ValueError("beta and thermal resistance must be positive")
        if self.interconnect_resistance_ohm < 0:
            raise ValueError("Resistance cannot be negative")
        if not 0 <= self.coupling_n_from_p <= 1 or not 0 <= self.coupling_p_from_n <= 1:
            raise ValueError("Coupling factors must be between zero and one")

def _sat_current(vg, vd, vth, beta):
    """Square-law baseline used only as a transparent stack-coupling kernel."""
    overdrive = max(vg - vth, 0.0)
    return 0.5 * beta * min(overdrive, abs(vd)) ** 2

def interlayer_capacitance_f(geometry: StackGeometry, epsilon0=8.8541878128e-12):
    geometry.validate()
    return epsilon0 * geometry.dielectric_k * geometry.overlap_area_m2 / geometry.interlayer_gap_m

def evaluate_stack(geometry: StackGeometry, bias: StackBias, p: StackParameters):
    geometry.validate()
    p.validate()
    if bias.temperature_k <= 0:
        raise ValueError("Temperature must be above absolute zero")
    # Opposite-polarity channels are expressed in positive gate overdrive.
    c_inter = interlayer_capacitance_f(geometry)
    coupling_n = p.coupling_n_from_p * bias.vgp
    coupling_p = p.coupling_p_from_n * bias.vgn
    vn_eff = bias.vgn - p.vth_n + coupling_n
    vp_eff = -bias.vgp - p.vth_p_abs + coupling_p
    temp_factor = (300.0 / bias.temperature_k) ** p.mobility_temp_exponent
    in0 = _sat_current(vn_eff, bias.vdn, 0.0, p.beta_n_a_v2 * temp_factor)
    ip0 = _sat_current(vp_eff, bias.vdp, 0.0, p.beta_p_a_v2 * temp_factor)
    total_power = in0 * abs(bias.vdn) + ip0 * abs(bias.vdp)
    delta_t = p.thermal_resistance_k_w * total_power
    temperature = bias.temperature_k + delta_t
    thermal_factor = (bias.temperature_k / temperature) ** p.mobility_temp_exponent
    in_final, ip_final = in0 * thermal_factor, ip0 * thermal_factor
    return {
        "i_n_a": in_final, "i_p_a": ip_final,
        "interlayer_capacitance_f": c_inter,
        "power_w": in_final * abs(bias.vdn) + ip_final * abs(bias.vdp),
        "estimated_junction_temperature_k": temperature,
        "effective_n_gate_v": vn_eff, "effective_p_gate_v": vp_eff,
        "interconnect_resistance_ohm": p.interconnect_resistance_ohm,
    }
