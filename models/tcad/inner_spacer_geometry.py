"""Generate simple inner-spacer envelopes at channel ends."""
def inner_spacer_regions(tier,z_center):
    length=tier.get("inner_spacer_length_m",0.0)
    if length<=0: return []
    W=tier["sheet_width_m"]; T=tier["sheet_thickness_m"]
    n=tier["sheet_count"]; gap=tier.get("inter_sheet_gap_m",0.0)
    total=n*T+(n-1)*gap; z0=z_center-total/2; z1=z_center+total/2
    L=tier["gate_length_m"]
    return [
      {"name":tier["polarity"]+"_inner_spacer_source","op":"box",
       "material_id":tier.get("spacer_material_id","sio2"),
       "bounds_m":{"x":[-length,0],"y":[-W/2,W/2],"z":[z0,z1]},
       "tier":tier["polarity"],"role":"inner_spacer"},
      {"name":tier["polarity"]+"_inner_spacer_drain","op":"box",
       "material_id":tier.get("spacer_material_id","sio2"),
       "bounds_m":{"x":[L,L+length],"y":[-W/2,W/2],"z":[z0,z1]},
       "tier":tier["polarity"],"role":"inner_spacer"}
    ]
