"""Create tier-level shared source/drain epitaxy envelopes.

These envelopes deliberately describe merged epitaxy as a CSG region; they
must not be treated as per-sheet rectangular doping blocks.
"""
def shared_epitaxy_regions(tier, z_center):
    W=tier["sheet_width_m"]; T=tier["sheet_thickness_m"]
    n=tier["sheet_count"]; gap=tier.get("inter_sheet_gap_m",0.0)
    ext=tier.get("source_drain_extension_m",tier["gate_length_m"])
    total_h=n*T+(n-1)*gap
    z0=z_center-total_h/2; z1=z_center+total_h/2
    if ext<=0: raise ValueError("source/drain extension must be positive")
    return [
      {"name":tier["polarity"]+"_shared_source_epi","op":"box",
       "material_id":tier.get("source_drain_material_id","silicon"),
       "bounds_m":{"x":[-ext,0],"y":[-W/2,W/2],"z":[z0,z1]},
       "tier":tier["polarity"],"role":"source_epitaxy",
       "requires_process_calibration":True},
      {"name":tier["polarity"]+"_shared_drain_epi","op":"box",
       "material_id":tier.get("source_drain_material_id","silicon"),
       "bounds_m":{"x":[tier["gate_length_m"],tier["gate_length_m"]+ext],
                   "y":[-W/2,W/2],"z":[z0,z1]},
       "tier":tier["polarity"],"role":"drain_epitaxy",
       "requires_process_calibration":True}
    ]
