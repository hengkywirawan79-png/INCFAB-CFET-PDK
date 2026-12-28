"""N/P tier epitaxy thickness and composition profile descriptors."""
def tier_profile(tier, thickness_nm, composition=None, doping_cm3=None, uniformity_pct=0.0):
    if tier not in ("n","p") or thickness_nm<=0 or uniformity_pct<0:
        raise ValueError("invalid tier or thickness/uniformity")
    if doping_cm3 is not None and doping_cm3<0: raise ValueError("doping cannot be negative")
    return {"tier":tier,"nominal_thickness_nm":float(thickness_nm),
            "composition":composition or {},"doping_cm3":doping_cm3,
            "within_wafer_uniformity_pct":float(uniformity_pct)}
