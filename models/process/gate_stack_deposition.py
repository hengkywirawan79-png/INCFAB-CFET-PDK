"""Conformal gate-stack thickness bookkeeping."""
def gate_stack(high_k_nm, interfacial_oxide_nm, workfunction_metal_nm,
               fill_metal_nm, conformality=1.0):
    vals=(high_k_nm,interfacial_oxide_nm,workfunction_metal_nm,fill_metal_nm)
    if any(v<0 for v in vals) or high_k_nm<=0 or fill_metal_nm<=0 or not 0<conformality<=1:
        raise ValueError("invalid gate-stack thickness or conformality")
    return {"high_k_nm":float(high_k_nm),"interfacial_oxide_nm":float(interfacial_oxide_nm),
            "workfunction_metal_nm":float(workfunction_metal_nm),"fill_metal_nm":float(fill_metal_nm),
            "conformality":float(conformality),
            "effective_sidewall_high_k_nm":float(high_k_nm*conformality)}
