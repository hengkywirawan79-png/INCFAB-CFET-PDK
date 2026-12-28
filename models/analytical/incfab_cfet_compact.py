"""Integrated reduced-order CFET compact model.

Research implementation, not calibrated or signoff-ready. Uses a smooth
softplus inversion function, explicit four-terminal charge partition, numeric
small-signal derivatives, and iterative series-resistance correction.
SI units throughout.
"""
from dataclasses import dataclass
from math import exp, log1p

@dataclass(frozen=True)
class CompactParams:
    vth_n_v: float = 0.30
    vth_p_abs_v: float = 0.30
    beta_n_a_v2: float = 1e-3
    beta_p_a_v2: float = 1e-3
    slope_n_v: float = 0.08
    slope_p_v: float = 0.08
    cox_n_f: float = 1e-15
    cox_p_f: float = 1e-15
    overlap_gs_n_f: float = 0.0
    overlap_gd_n_f: float = 0.0
    overlap_gs_p_f: float = 0.0
    overlap_gd_p_f: float = 0.0
    rsource_n_ohm: float = 0.0
    rdrain_n_ohm: float = 0.0
    rsource_p_ohm: float = 0.0
    rdrain_p_ohm: float = 0.0
    mobility_temp_exponent: float = 1.5
    nominal_temp_k: float = 300.0

    def validate(self):
        positive = (self.slope_n_v, self.slope_p_v, self.nominal_temp_k)
        if any(x <= 0 for x in positive):
            raise ValueError("Slope voltages and nominal temperature must be positive")
        if min(self.beta_n_a_v2, self.beta_p_a_v2, self.cox_n_f, self.cox_p_f) < 0:
            raise ValueError("Current and capacitance parameters cannot be negative")
        resistances = (self.rsource_n_ohm, self.rdrain_n_ohm,
                       self.rsource_p_ohm, self.rdrain_p_ohm)
        caps = (self.overlap_gs_n_f, self.overlap_gd_n_f,
                self.overlap_gs_p_f, self.overlap_gd_p_f)
        if min(resistances) < 0 or min(caps) < 0:
            raise ValueError("Parasitics cannot be negative")

def _softplus(x):
    # Stable softplus.
    if x > 40:
        return x
    if x < -40:
        return exp(x)
    return log1p(exp(x))

def _smooth_channel(vgs, vds, vth, slope, beta, temp_factor):
    """Smooth source/drain-symmetric current kernel, positive for positive vds."""
    u_s = slope * _softplus((vgs - vth) / slope)
    u_d = slope * _softplus((vgs - vds - vth) / slope)
    return 0.5 * beta * temp_factor * (u_s*u_s - u_d*u_d)

def _solve_branch(vg, vd, vth, slope, beta, temp_factor, rs, rd, iterations=80):
    # Internal terminal voltages are solved by fixed-point relaxation.
    if rs == 0 and rd == 0:
        return _smooth_channel(vg, vd, vth, slope, beta, temp_factor)
    current = _smooth_channel(vg, vd, vth, slope, beta, temp_factor)
    for _ in range(iterations):
        vgs_i = vg - current * rs
        vds_i = vd - current * (rs + rd)
        target = _smooth_channel(vgs_i, vds_i, vth, slope, beta, temp_factor)
        updated = 0.5 * current + 0.5 * target
        if abs(updated-current) <= 1e-12 * max(1.0, abs(updated)):
            current = updated
            break
        current = updated
    return current

def evaluate(params: CompactParams, vgn, vdn, vgp, vdp, temperature_k=300.0):
    params.validate()
    if temperature_k <= 0:
        raise ValueError("Temperature must be positive")
    tf = (params.nominal_temp_k / temperature_k) ** params.mobility_temp_exponent
    # P-device terminal voltages are polarity-normalized.
    in_a = _solve_branch(vgn, vdn, params.vth_n_v, params.slope_n_v,
                         params.beta_n_a_v2, tf,
                         params.rsource_n_ohm, params.rdrain_n_ohm)
    ip_norm = _solve_branch(-vgp, -vdp, params.vth_p_abs_v, params.slope_p_v,
                            params.beta_p_a_v2, tf,
                            params.rsource_p_ohm, params.rdrain_p_ohm)
    return {"i_n_a": in_a, "i_p_a": -ip_norm}

def terminal_charges(params: CompactParams, vgn, vdn, vgp, vdp):
    """Four-terminal per-device charges; each device's four charges sum to zero.

    Intrinsic channel charge is partitioned 50/50 between source and drain.
    This symmetric partition is a transparent approximation, not Ward-Dutton.
    """
    params.validate()
    # Gate-to-channel charge proxy from overdrive; charge is referenced to source.
    qgn = params.cox_n_f * (vgn - params.vth_n_v)
    qgp = params.cox_p_f * (vgp + params.vth_p_abs_v)
    qdn = params.overlap_gd_n_f * (vgn-vdn)
    qdp = params.overlap_gd_p_f * (vgp-vdp)
    qsn = params.overlap_gs_n_f * vgn
    qsp = params.overlap_gs_p_f * vgp
    # Assign gate charge to channel terminals, then add overlap charges.
    qn_d = -0.5*qgn - qdn
    qn_s = -0.5*qgn - qsn
    qn_g = qgn + qdn + qsn
    qp_d = -0.5*qgp - qdp
    qp_s = -0.5*qgp - qsp
    qp_g = qgp + qdp + qsp
    # Body terminal closes charge balance for each device.
    qn_b = -(qn_g+qn_d+qn_s)
    qp_b = -(qp_g+qp_d+qp_s)
    return {
        "n": {"qg_c": qn_g, "qd_c": qn_d, "qs_c": qn_s, "qb_c": qn_b},
        "p": {"qg_c": qp_g, "qd_c": qp_d, "qs_c": qp_s, "qb_c": qp_b},
    }

def small_signal_gm_gds(params, vgn, vdn, vgp, vdp, device="n", step_v=1e-5):
    if step_v <= 0:
        raise ValueError("step_v must be positive")
    if device not in ("n", "p"):
        raise ValueError("device must be 'n' or 'p'")
    def current(g, d):
        r = evaluate(params, g, d, vgp, vdp)
        return r["i_n_a"] if device == "n" else r["i_p_a"]
    base_g, base_d = (vgn, vdn) if device == "n" else (vgp, vdp)
    gm = (current(base_g+step_v, base_d)-current(base_g-step_v, base_d))/(2*step_v)
    gds = (current(base_g, base_d+step_v)-current(base_g, base_d-step_v))/(2*step_v)
    return {"gm_s": gm, "gds_s": gds}
