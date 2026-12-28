"""N/P CFET operating-point orchestration using supplied tier evaluators."""
def evaluate_cfet_operating_point(vg_n, vg_p, vd_n, vd_p, evaluator_n, evaluator_p):
    n=evaluator_n(float(vg_n),float(vd_n)); p=evaluator_p(float(vg_p),float(vd_p))
    if not isinstance(n,dict) or not isinstance(p,dict):
        raise TypeError("tier evaluators must return dictionaries")
    return {"n_tier":n,"p_tier":p,
            "total_supply_current_a":float(n.get("supply_current_a",0.0))+
                                      float(p.get("supply_current_a",0.0))}
