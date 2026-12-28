"""INCFAB CFET analytical extensions: exploratory long-channel corrections.

These functions are modular research approximations, not a validated compact
model. SI units are used. They are deliberately separated so each effect can
be independently enabled, disabled, tested, and later calibrated.
"""
from dataclasses import dataclass
from math import exp, log, log1p


@dataclass(frozen=True)
class AdvancedParameters:
    polarity: str
    width_m: float
    length_m: float
    mobility_m2_vs: float
    cox_f_m2: float
    vth0_v: float
    subthreshold_swing_v_dec: float
    dibl_v_per_v: float = 0.0
    channel_length_modulation_per_v: float = 0.0
    vsat_m_s: float = 1.0e5
    mobility_degradation_per_v: float = 0.0
    temperature_k: float = 300.0
    thermal_resistance_k_w: float = 0.0

    def validate(self):
        if self.polarity not in ("n", "p"):
            raise ValueError("polarity must be n or p")
        for name in ("width_m", "length_m", "mobility_m2_vs", "cox_f_m2",
                     "subthreshold_swing_v_dec", "vsat_m_s", "temperature_k"):
            if getattr(self, name) <= 0:
                raise ValueError(name + " must be positive")
        for name in ("dibl_v_per_v", "channel_length_modulation_per_v",
                     "mobility_degradation_per_v", "thermal_resistance_k_w"):
            if getattr(self, name) < 0:
                raise ValueError(name + " must be non-negative")
        if self.vth0_v < 0:
            raise ValueError("vth0_v is a non-negative magnitude")


def polarity_normalized(polarity, gate_v, drain_v, source_v):
    if polarity not in ("n", "p"):
        raise ValueError("polarity must be n or p")
    sign = 1.0 if polarity == "n" else -1.0
    return sign * (gate_v - source_v), sign * (drain_v - source_v)


def softplus(x):
    """Stable softplus approximation."""
    if x > 40.0:
        return x
    if x < -40.0:
        return exp(x)
    return log1p(exp(x))


def effective_threshold(vth0_v, dibl_v_per_v, vds_v):
    """Threshold magnitude reduced by DIBL; vds_v is normalized nonnegative."""
    if vth0_v < 0 or dibl_v_per_v < 0 or vds_v < 0:
        raise ValueError("threshold, DIBL coefficient, and VDS must be nonnegative")
    return max(0.0, vth0_v - dibl_v_per_v * vds_v)


def effective_mobility(mu0, degradation_per_v, vgs_overdrive_v):
    """First-order vertical-field mobility degradation."""
    if mu0 <= 0 or degradation_per_v < 0:
        raise ValueError("invalid mobility parameters")
    return mu0 / (1.0 + degradation_per_v * max(0.0, vgs_overdrive_v))


def subthreshold_current(p, vgs_v, vds_v, vth_v):
    """Weak-inversion current approximation, returned as positive magnitude.

    Uses a normalized swing S in volts/decade. No leakage floor or GIDL model.
    """
    p.validate()
    if vds_v < 0:
        raise ValueError("vds_v must be nonnegative")
    thermal_voltage = 8.617333262e-5 * p.temperature_k
    n_factor = p.subthreshold_swing_v_dec / (log(10.0) * thermal_voltage)
    n_factor = max(1.0, n_factor)
    exponent = (vgs_v - vth_v) / (n_factor * thermal_voltage)
    exponent = min(40.0, max(-80.0, exponent))
    beta = p.mobility_m2_vs * p.cox_f_m2 * p.width_m / p.length_m
    prefactor = beta * (n_factor * thermal_voltage) ** 2
    return prefactor * exp(exponent) * (1.0 - exp(-min(vds_v / thermal_voltage, 40.0)))


def saturation_drain_voltage(vov_v, length_m, vsat_m_s, mobility_m2_vs):
    """Approximate velocity-saturation transition voltage."""
    if min(length_m, vsat_m_s, mobility_m2_vs) <= 0:
        raise ValueError("length, saturation velocity, and mobility must be positive")
    if vov_v <= 0:
        return 0.0
    field_limit = vsat_m_s * length_m / mobility_m2_vs
    return min(vov_v, field_limit)


def strong_inversion_current(p, vgs_v, vds_v):
    """Positive-magnitude current with mobility degradation, velocity sat, CLM."""
    p.validate()
    if vds_v < 0:
        raise ValueError("vds_v must be nonnegative")
    vth = effective_threshold(p.vth0_v, p.dibl_v_per_v, vds_v)
    vov = vgs_v - vth
    if vov <= 0 or vds_v == 0:
        return 0.0

    mu = effective_mobility(p.mobility_m2_vs,
                            p.mobility_degradation_per_v, vov)
    beta = mu * p.cox_f_m2 * p.width_m / p.length_m
    vdsat = saturation_drain_voltage(vov, p.length_m, p.vsat_m_s, mu)
    if vds_v < vdsat:
        current = beta * (vov * vds_v - 0.5 * vds_v * vds_v)
    else:
        current = beta * (vov * vdsat - 0.5 * vdsat * vdsat)
    current *= 1.0 + p.channel_length_modulation_per_v * max(0.0, vds_v - vdsat)
    return max(0.0, current)


def drain_current_a(p, gate_v, drain_v, source_v):
    """Signed conventional drain current using positive-into-drain convention."""
    p.validate()
    vgs, vds = polarity_normalized(p.polarity, gate_v, drain_v, source_v)
    if vds < 0:
        # Swap source/drain to obtain a symmetric first-order reverse-current estimate.
        return -drain_current_a(p, gate_v, source_v, drain_v)
    vth = effective_threshold(p.vth0_v, p.dibl_v_per_v, vds)
    if vgs <= vth:
        magnitude = subthreshold_current(p, vgs, vds, vth)
    else:
        magnitude = strong_inversion_current(p, vgs, vds)
    return (1.0 if p.polarity == "n" else -1.0) * magnitude


def first_order_gate_capacitance(p):
    """Intrinsic oxide-area estimate Cox*W*L; excludes overlap/fringing."""
    p.validate()
    return p.cox_f_m2 * p.width_m * p.length_m


def self_heated_temperature_k(ambient_k, power_w, thermal_resistance_k_w):
    """Single-node steady-state estimate Tj = Tamb + P*Rth."""
    if ambient_k <= 0 or power_w < 0 or thermal_resistance_k_w < 0:
        raise ValueError("invalid thermal inputs")
    return ambient_k + power_w * thermal_resistance_k_w
