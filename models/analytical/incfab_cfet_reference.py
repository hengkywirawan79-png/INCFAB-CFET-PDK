"""INCFAB CFET PDK analytical reference model.

Long-channel square-law MOSFET baseline only. Not a calibrated CFET model.
Terminal convention: returned drain current is conventional current entering
the drain terminal. Positive magnitude for nFET, negative for pFET.
All values use SI units.
"""
from dataclasses import dataclass
from math import sqrt
from typing import Literal


@dataclass(frozen=True)
class DeviceParameters:
    polarity: Literal["n", "p"]
    width_m: float
    length_m: float
    mobility_m2_vs: float
    oxide_capacitance_f_m2: float
    threshold_v: float
    body_effect_gamma_v_sqrt_v: float = 0.0
    surface_potential_v: float = 0.7
    mobility_temp_exponent: float = 1.5
    reference_temperature_k: float = 300.0

    def validate(self) -> None:
        if self.polarity not in ("n", "p"):
            raise ValueError("polarity must be 'n' or 'p'")
        positive = {
            "width_m": self.width_m,
            "length_m": self.length_m,
            "mobility_m2_vs": self.mobility_m2_vs,
            "oxide_capacitance_f_m2": self.oxide_capacitance_f_m2,
            "surface_potential_v": self.surface_potential_v,
            "reference_temperature_k": self.reference_temperature_k,
        }
        for name, value in positive.items():
            if value <= 0:
                raise ValueError(f"{name} must be positive")
        if self.threshold_v < 0:
            raise ValueError("threshold_v is a non-negative magnitude")
        if self.body_effect_gamma_v_sqrt_v < 0:
            raise ValueError("body-effect gamma must be non-negative")


@dataclass(frozen=True)
class OperatingPoint:
    gate_v: float
    drain_v: float
    source_v: float
    body_v: float
    temperature_k: float = 300.0


def threshold_magnitude(p: DeviceParameters, op: OperatingPoint) -> float:
    """Return polarity-normalized threshold magnitude with body effect."""
    p.validate()
    sign = 1.0 if p.polarity == "n" else -1.0
    vsb_eff = sign * (op.source_v - op.body_v)
    radicand = p.surface_potential_v + vsb_eff
    if radicand <= 0:
        raise ValueError("body-bias condition makes sqrt argument non-positive")
    return (p.threshold_v + p.body_effect_gamma_v_sqrt_v
            * (sqrt(radicand) - sqrt(p.surface_potential_v)))


def drain_current_a(p: DeviceParameters, op: OperatingPoint) -> float:
    """Return drain current in amperes using a piecewise square-law model.

    Subthreshold current, channel-length modulation, DIBL, velocity saturation,
    quantum effects, self-heating, and parasitic resistances are omitted.
    """
    p.validate()
    if op.temperature_k <= 0:
        raise ValueError("temperature_k must be positive")

    sign = 1.0 if p.polarity == "n" else -1.0
    vgs = sign * (op.gate_v - op.source_v)
    vds = sign * (op.drain_v - op.source_v)
    vth = threshold_magnitude(p, op)

    if vds < 0:
        # Swap source/drain orientation for reverse operation; this baseline
        # keeps a signed current convention but does not model asymmetry.
        return -drain_current_a(
            p, OperatingPoint(op.gate_v, op.source_v, op.drain_v,
                              op.body_v, op.temperature_k)
        )

    overdrive = vgs - vth
    if overdrive <= 0 or vds == 0:
        return 0.0

    mobility = (p.mobility_m2_vs
                * (op.temperature_k / p.reference_temperature_k)
                ** (-p.mobility_temp_exponent))
    beta = mobility * p.oxide_capacitance_f_m2 * p.width_m / p.length_m

    if vds < overdrive:
        current_magnitude = beta * (overdrive * vds - 0.5 * vds * vds)
    else:
        current_magnitude = 0.5 * beta * overdrive * overdrive
    return sign * current_magnitude
