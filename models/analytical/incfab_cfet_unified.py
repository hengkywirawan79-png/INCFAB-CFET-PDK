"""Unified continuous-current and first-order charge reference.

Exploratory EKV-inspired channel-current expression with a simple charge
partition. This is not BSIM/EKV, not a calibrated CFET compact model, and not
suitable for signoff. SI units throughout.
"""
from dataclasses import dataclass
from math import exp, log1p
from typing import Literal

K_B_OVER_Q = 8.617333262e-5  # V/K


@dataclass(frozen=True)
class UnifiedParameters:
    polarity: Literal["n", "p"]
    width_m: float
    length_m: float
    mobility_m2_vs: float
    cox_f_m2: float
    threshold_v: float
    slope_factor: float = 1.5
    dibl_v_per_v: float = 0.0
    channel_length_modulation_per_v: float = 0.0
    contact_resistance_ohm: float = 0.0
    thermal_resistance_k_w: float = 0.0
    ambient_temperature_k: float = 300.0

    def validate(self):
        if self.polarity not in ("n", "p"):
            raise ValueError("polarity must be n or p")
        for key in ("width_m", "length_m", "mobility_m2_vs", "cox_f_m2",
                    "slope_factor", "ambient_temperature_k"):
            if getattr(self, key) <= 0:
                raise ValueError(key + " must be positive")
        for key in ("threshold_v", "dibl_v_per_v",
                    "channel_length_modulation_per_v",
                    "contact_resistance_ohm", "thermal_resistance_k_w"):
            if getattr(self, key) < 0:
                raise ValueError(key + " must be non-negative")


def _softplus(x):
    if x > 40.0:
        return x
    if x < -40.0:
        return exp(x)
    return log1p(exp(x))


def _normalized(p, vg, vd, vs, vb):
    sign = 1.0 if p.polarity == "n" else -1.0
    return (sign * (vg - vs), sign * (vd - vs), sign * (vs - vb))


def _channel_current_magnitude(p, vgs, vds, temp_k):
    """Continuous EKV-inspired forward channel current magnitude."""
    if temp_k <= 0:
        raise ValueError("temperature must be positive")
    if vds < 0:
        raise ValueError("normalized drain bias must be nonnegative")
    vt = K_B_OVER_Q * temp_k
    nvt = p.slope_factor * vt
    vth = max(0.0, p.threshold_v - p.dibl_v_per_v * vds)
    # EKV-inspired difference of squared softplus terms. The prefactor
    # produces current units: (A/V^2)*V^2.
    u_f = _softplus((vgs - vth) / (2.0 * nvt))
    u_r = _softplus((vgs - vth - vds) / (2.0 * nvt))
    ispec = 2.0 * p.slope_factor * p.mobility_m2_vs * p.cox_f_m2 * (
        p.width_m / p.length_m
    ) * vt * vt
    current = ispec * max(0.0, u_f * u_f - u_r * u_r)
    # First-order output-conductance correction, referenced to VDS.
    current *= 1.0 + p.channel_length_modulation_per_v * vds
    return current


def drain_current_a(p, gate_v, drain_v, source_v, body_v=0.0,
                    temperature_k=None, max_iterations=50):
    """Signed terminal drain current, including optional series-R iteration.

    Contact resistance is represented as a lumped source+drain series value
    split equally. The internal-bias iteration is approximate.
    """
    p.validate()
    temp = p.ambient_temperature_k if temperature_k is None else temperature_k
    vgs, vds, _ = _normalized(p, gate_v, drain_v, source_v, body_v)
    sign = 1.0 if p.polarity == "n" else -1.0
    if vds < 0:
        return -drain_current_a(p, gate_v, source_v, drain_v, body_v,
                                temp, max_iterations)
    if p.contact_resistance_ohm == 0:
        return sign * _channel_current_magnitude(p, vgs, vds, temp)

    current = 0.0
    r_each = 0.5 * p.contact_resistance_ohm
    for _ in range(max_iterations):
        internal_vgs = vgs - abs(current) * r_each
        internal_vds = max(0.0, vds - abs(current) * 2.0 * r_each)
        updated = _channel_current_magnitude(p, internal_vgs, internal_vds, temp)
        if abs(updated - abs(current)) <= max(1e-15, 1e-7 * updated):
            current = updated
            break
        current = 0.5 * abs(current) + 0.5 * updated
    return sign * current


def terminal_charges_c(p, gate_v, drain_v, source_v, body_v=0.0):
    """Simple inversion-charge partition with exact total-charge conservation.

    Returns intrinsic terminal charges (Qg, Qd, Qs, Qb). The partition factor
    is a heuristic interpolation and is not a calibrated Ward-Dutton solution.
    """
    p.validate()
    vgs, vds, _ = _normalized(p, gate_v, drain_v, source_v, body_v)
    sign = 1.0 if p.polarity == "n" else -1.0
    vt = K_B_OVER_Q * p.ambient_temperature_k
    nvt = p.slope_factor * vt
    vov_soft = 2.0 * nvt * _softplus((vgs - p.threshold_v) / (2.0 * nvt))
    qinv_mag = p.cox_f_m2 * p.width_m * p.length_m * vov_soft
    # Approximate drain partition: 1/2 at low VDS, tending toward 1/3
    # as the channel approaches pinch-off. Bounded for numerical safety.
    ratio = min(1.0, max(0.0, vds / max(vov_soft, 1e-12)))
    drain_fraction = 0.5 - ratio / 6.0
    q_channel = -sign * qinv_mag
    qd = q_channel * drain_fraction
    qs = q_channel - qd
    qg = -(qd + qs)
    qb = 0.0
    return {"Qg": qg, "Qd": qd, "Qs": qs, "Qb": qb}


def small_signal_gm_gds(p, gate_v, drain_v, source_v, body_v=0.0,
                        temperature_k=None, step_v=1e-5):
    """Central finite-difference gm and gds; derivative of signed Id."""
    if step_v <= 0:
        raise ValueError("step_v must be positive")
    temp = p.ambient_temperature_k if temperature_k is None else temperature_k
    ip = drain_current_a(p, gate_v + step_v, drain_v, source_v, body_v, temp)
    im = drain_current_a(p, gate_v - step_v, drain_v, source_v, body_v, temp)
    gm = (ip - im) / (2.0 * step_v)
    ip = drain_current_a(p, gate_v, drain_v + step_v, source_v, body_v, temp)
    im = drain_current_a(p, gate_v, drain_v - step_v, source_v, body_v, temp)
    gds = (ip - im) / (2.0 * step_v)
    return {"gm_s": gm, "gds_s": gds}


def self_consistent_temperature_k(p, gate_v, drain_v, source_v,
                                  body_v=0.0, max_iterations=100,
                                  tolerance_k=1e-6):
    """Fixed-point steady-state electrothermal iteration."""
    p.validate()
    temp = p.ambient_temperature_k
    if p.thermal_resistance_k_w == 0:
        return temp
    for _ in range(max_iterations):
        current = abs(drain_current_a(p, gate_v, drain_v, source_v,
                                      body_v, temp))
        sign = 1.0 if p.polarity == "n" else -1.0
        _, vds, _ = _normalized(p, gate_v, drain_v, source_v, body_v)
        power = current * max(0.0, vds)
        next_temp = p.ambient_temperature_k + power * p.thermal_resistance_k_w
        if abs(next_temp - temp) < tolerance_k:
            return next_temp
        temp = 0.5 * temp + 0.5 * next_temp
    return temp
