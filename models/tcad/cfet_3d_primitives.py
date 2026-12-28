"""Generate an axis-aligned box primitive manifest for a stacked nanosheet CFET.

The output is a CAD/TCAD adapter input, not a conformal B-rep or mesh. Gate
shell slabs are separate primitives and require Boolean union/difference and
corner treatment in a downstream geometry engine.
"""
def _box(name, material, x0, x1, y0, y1, z0, z1, tier, region):
    if not (x1 > x0 and y1 > y0 and z1 > z0):
        raise ValueError("Every primitive must have positive extent: " + name)
    return {"name":name,"material_id":material,"tier":tier,"region_type":region,
            "bounds_m":{"x":[x0,x1],"y":[y0,y1],"z":[z0,z1]}}

def generate_primitives(geometry):
    tiers=geometry.get("tiers",[])
    if len(tiers)!=2 or {t.get("polarity") for t in tiers}!={"n","p"}:
        raise ValueError("Expected exactly one n tier and one p tier")
    inter=geometry.get("inter_tier_dielectric_thickness_m")
    if inter is None or inter <= 0:
        raise ValueError("Positive inter-tier dielectric thickness is required")
    overlay=geometry.get("overlay_m",{"x":0.0,"y":0.0,"z":0.0})
    if set(overlay) < {"x","y","z"}:
        raise ValueError("overlay_m requires x, y and z")
    ordered=sorted(tiers,key=lambda t: 0 if t["polarity"]=="n" else 1)
    tier_heights=[]
    for t in ordered:
        count=t["sheet_count"]; thick=t["sheet_thickness_m"]
        gap=t.get("inter_sheet_gap_m",0.0)
        if count<1 or thick<=0 or gap<0: raise ValueError("Invalid sheet stack")
        tier_heights.append(count*thick+(count-1)*gap)
    total=tier_heights[0]+inter+tier_heights[1]
    zbase=-total/2.0
    primitives=[]; tier_centers={}
    for idx,t in enumerate(ordered):
        pol=t["polarity"]; L=t["gate_length_m"]; W=t["sheet_width_m"]
        T=t["sheet_thickness_m"]; count=t["sheet_count"]; gap=t.get("inter_sheet_gap_m",0.0)
        src=t.get("source_drain_extension_m",L)
        drn=t.get("drain_extension_m",src)
        spacer=t.get("inner_spacer_length_m",0.0)
        eot=t.get("gate_eot_m",1e-9)
        metal=t.get("metal_gate_thickness_m",2e-9)
        if min(L,W,T,eot,metal)<=0 or min(src,drn,spacer)<0:
            raise ValueError("Invalid tier dimensions")
        center=zbase+tier_heights[idx]/2.0+(overlay["z"] if pol=="p" else 0.0)
        tier_centers[pol]=center
        for i in range(count):
            zc=center+(i-(count-1)/2.0)*(T+gap)
            # Channel and adjacent source/drain segments are contiguous.
            primitives.append(_box(f"{pol}_ch_{i}","silicon",0,L,-W/2,W/2,zc-T/2,zc+T/2,pol,"channel"))
            primitives.append(_box(f"{pol}_src_{i}","silicon",-src,0,-W/2,W/2,zc-T/2,zc+T/2,pol,"source"))
            primitives.append(_box(f"{pol}_drn_{i}","silicon",L,L+drn,-W/2,W/2,zc-T/2,zc+T/2,pol,"drain"))
            # Dielectric shell slabs; corners are deliberately not Boolean-merged.
            dy=eot
            for label,bounds in [
                ("top",( -W/2-dy,W/2+dy,zc+T/2,zc+T/2+dy)),
                ("bottom",(-W/2-dy,W/2+dy,zc-T/2-dy,zc-T/2)),
                ("side_l",(-W/2-dy,-W/2,zc-T/2,zc+T/2)),
                ("side_r",(W/2,W/2+dy,zc-T/2,zc+T/2))]:
                y0,y1,z0,z1=bounds
                primitives.append(_box(f"{pol}_hk_{i}_{label}","high_k_generic",0,L,y0,y1,z0,z1,pol,"gate_dielectric"))
            # Metal shell sits outside high-k; geometry engine must resolve corners.
            dm=metal
            for label,bounds in [
                ("top",(-W/2-dy-dm,W/2+dy+dm,zc+T/2+dy,zc+T/2+dy+dm)),
                ("bottom",(-W/2-dy-dm,W/2+dy+dm,zc-T/2-dy-dm,zc-T/2-dy)),
                ("side_l",(-W/2-dy-dm,-W/2-dy,zc-T/2-dy,zc+T/2+dy)),
                ("side_r",(W/2+dy,W/2+dy+dm,zc-T/2-dy,zc+T/2+dy))]:
                y0,y1,z0,z1=bounds
                primitives.append(_box(f"{pol}_gate_{i}_{label}","metal_gate_generic",0,L,y0,y1,z0,z1,pol,"gate_electrode"))
        zbase += tier_heights[idx] + (inter if idx==0 else 0.0)
    return {"geometry_id":geometry.get("geometry_id","unnamed"),
            "coordinate_system":{"x":"transport","y":"sheet_width","z":"stack_vertical"},
            "tier_centers_z_m":tier_centers,"primitives":primitives,
            "status":"axis_aligned_primitives_require_boolean_cleanup_and_mesh"}
