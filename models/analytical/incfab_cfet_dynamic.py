"""Dynamic charge utilities layered on the INCFAB compact research model."""
from .incfab_cfet_compact import CompactParams, terminal_charges

_TERMINALS = ("g", "d", "s", "b")

def _q_vector(params, device, vg, vd, vs, vb, step=1e-6):
    # Existing static charge model uses source as its local reference. The
    # body terminal closes charge balance; explicit common-mode dependence is
    # not represented in this reduced-order implementation.
    q = terminal_charges(params, vg-vs, vd-vs, 0.0, 0.0)[device]
    return [q["qg_c"], q["qd_c"], q["qs_c"], q["qb_c"]]

def capacitance_matrix(params: CompactParams, device, bias, delta_v=1e-5):
    """Numerical dQ_i/dV_j matrix for local terminal perturbations.

    bias maps g,d,s,b to terminal voltages. Because the base charge model uses
    source-referenced voltages and closes charge at body, this is a local
    approximate matrix, not a production intrinsic capacitance model.
    """
    if device not in ("n", "p") or delta_v <= 0:
        raise ValueError("device must be n/p and delta_v positive")
    base = {k: float(bias[k]) for k in _TERMINALS}
    matrix = []
    for qi in range(4):
        row = []
        for vj in _TERMINALS:
            plus, minus = dict(base), dict(base)
            plus[vj] += delta_v
            minus[vj] -= delta_v
            qp = _q_vector(params, device, **plus)[qi]
            qm = _q_vector(params, device, **minus)[qi]
            row.append((qp-qm)/(2*delta_v))
        matrix.append(row)
    return matrix

def terminal_charge_currents(params, device, bias, voltage_rates_v_s):
    """Return approximate terminal displacement currents I_i=sum_j C_ij*dV_j/dt."""
    c = capacitance_matrix(params, device, bias)
    rates = [voltage_rates_v_s[k] for k in _TERMINALS]
    return {t: sum(c[i][j]*rates[j] for j in range(4))
            for i, t in enumerate(_TERMINALS)}
