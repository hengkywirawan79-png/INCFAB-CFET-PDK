"""Constructive-solid-geometry descriptors for a research CFET cross-section.

This emits nested box/difference descriptors. A downstream CAD kernel must
perform exact Boolean operations, fillets, topology checks and meshing.
"""
def _box(name, material, bounds, tier, role):
    for axis in ("x","y","z"):
        lo,hi=bounds[axis]
        if hi<=lo: raise ValueError(f"Invalid {axis} extent in {name}")
    return {"name":name,"op":"box","material_id":material,"tier":tier,
            "role":role,"bounds_m":bounds}

def _shell(name, material, outer, inner, tier, role):
    return {"name":name,"op":"difference","material_id":material,"tier":tier,
            "role":role,"outer":outer,"subtract":[inner]}

def build_sheet_gate_csg(tier, z_center, index=0):
    L=tier["gate_length_m"]; W=tier["sheet_width_m"]; T=tier["sheet_thickness_m"]
    eot=tier["gate_eot_m"]; metal=tier.get("metal_gate_thickness_m",2e-9)
    if min(L,W,T,eot,metal)<=0: raise ValueError("Dimensions must be positive")
    inner={"x":[0,L],"y":[-W/2,W/2],"z":[z_center-T/2,z_center+T/2]}
    dielectric_outer={"x":[0,L],"y":[-W/2-eot,W/2+eot],
                      "z":[z_center-T/2-eot,z_center+T/2+eot]}
    metal_outer={"x":[0,L],"y":[-W/2-eot-metal,W/2+eot+metal],
                 "z":[z_center-T/2-eot-metal,z_center+T/2+eot+metal]}
    # Metal is outside the dielectric shell; subtract the complete dielectric
    # outer envelope to prevent the metal region occupying the dielectric.
    return [
      _box(f"{tier['polarity']}_channel_{index}","silicon",inner,tier["polarity"],"channel"),
      _shell(f"{tier['polarity']}_gate_dielectric_{index}","high_k_generic",
             _box("diel_outer","high_k_generic",dielectric_outer,tier["polarity"],"dielectric_outer"),
             _box("diel_inner_void","void",inner,tier["polarity"],"void"),tier["polarity"],"gate_dielectric"),
      _shell(f"{tier['polarity']}_gate_metal_{index}","metal_gate_generic",
             _box("metal_outer","metal_gate_generic",metal_outer,tier["polarity"],"metal_outer"),
             _box("metal_inner_void","void",dielectric_outer,tier["polarity"],"void"),tier["polarity"],"gate_electrode")
    ]

def build_tier_csg(tier, z_center):
    count=tier["sheet_count"]; thick=tier["sheet_thickness_m"]
    gap=tier.get("inter_sheet_gap_m",0.0)
    out=[]
    for i in range(count):
        z=z_center+(i-(count-1)/2)*(thick+gap)
        out.extend(build_sheet_gate_csg(tier,z,i))
    return out
