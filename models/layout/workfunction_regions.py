"""Spatial work-function region assignment for independent N/P gates."""
def assign_workfunction_regions(n_gate,p_gate,n_wf_ev,p_wf_ev):
    if n_wf_ev<=0 or p_wf_ev<=0: raise ValueError("work-function values must be positive eV")
    return [{"gate":n_gate["name"],"tier":"N","workfunction_eV":float(n_wf_ev),
             "bounds_nm":n_gate["bounds_nm"]},
            {"gate":p_gate["name"],"tier":"P","workfunction_eV":float(p_wf_ev),
             "bounds_nm":p_gate["bounds_nm"]}]
