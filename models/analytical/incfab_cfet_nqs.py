"""Single-pole NQS response approximation; not a distributed channel solution."""

def nqs_state(target_charge_c, previous_charge_c, dt_s, tau_s):
    if dt_s <= 0 or tau_s <= 0:
        raise ValueError("dt_s and tau_s must be positive")
    alpha = dt_s/(tau_s+dt_s)
    return previous_charge_c + alpha*(target_charge_c-previous_charge_c)

def nqs_displacement_current_a(new_charge_c, old_charge_c, dt_s):
    if dt_s <= 0:
        raise ValueError("dt_s must be positive")
    return (new_charge_c-old_charge_c)/dt_s
