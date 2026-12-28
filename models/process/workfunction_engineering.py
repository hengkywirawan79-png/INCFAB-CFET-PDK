"""Effective work-function bookkeeping for metal-gate stacks."""
def effective_workfunction_ev(layer_workfunctions_ev, thickness_weights=None):
    if not layer_workfunctions_ev: raise ValueError("at least one work function is required")
    import numpy as np
    w=np.asarray(layer_workfunctions_ev,float)
    weights=np.ones_like(w) if thickness_weights is None else np.asarray(thickness_weights,float)
    if weights.shape!=w.shape or np.any(weights<0) or weights.sum()<=0:
        raise ValueError("weights must match and have positive sum")
    return float(np.dot(w,weights)/weights.sum())
def threshold_target_check(vt_n_v,vt_p_v, target_n_v, target_p_v, tolerance_v):
    if tolerance_v<0: raise ValueError("tolerance must be nonnegative")
    return {"n_pass":abs(vt_n_v-target_n_v)<=tolerance_v,
            "p_pass":abs(vt_p_v-target_p_v)<=tolerance_v}
