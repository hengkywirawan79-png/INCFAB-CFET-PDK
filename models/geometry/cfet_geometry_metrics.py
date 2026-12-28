"""First-order geometry metrics; not a 3D field or process simulator."""
def tier_metrics(tier):
    w=tier["sheet_width_m"]
    t=tier["sheet_thickness_m"]
    length=tier["gate_length_m"]
    count=tier["sheet_count"]
    if min(w,t,length,count) <= 0:
        raise ValueError("sheet dimensions and count must be positive")
    perimeter=2.0*(w+t)
    return {
        "gated_perimeter_per_sheet_m":perimeter,
        "gated_area_per_sheet_m2":perimeter*length,
        "total_gated_area_m2":perimeter*length*count,
        "channel_cross_section_per_sheet_m2":w*t,
        "total_channel_cross_section_m2":w*t*count,
        "sheet_aspect_ratio":w/t
    }

def cfet_metrics(geometry):
    tiers=geometry["tiers"]
    if len(tiers)!=2 or {t["polarity"] for t in tiers}!={"n","p"}:
        raise ValueError("geometry must contain exactly one n and one p tier")
    return {tier["polarity"]:tier_metrics(tier) for tier in tiers}
