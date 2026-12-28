"""Build a solver-neutral region manifest from a CFET geometry JSON object.

This does not create a conformal 3D mesh or vendor-specific TCAD deck.
"""
from copy import deepcopy

def build_region_manifest(geometry, materials=None):
    if len(geometry.get("tiers", [])) != 2:
        raise ValueError("Exactly two tiers (one n and one p) are required")
    tiers = geometry["tiers"]
    polarities = [t.get("polarity") for t in tiers]
    if sorted(polarities) != ["n", "p"]:
        raise ValueError("Exactly one n tier and one p tier are required")
    regions = []
    for tier in tiers:
        pol = tier["polarity"]
        for name, material in (
            ("channel", "silicon"),
            ("source", "silicon"),
            ("drain", "silicon"),
            ("gate_dielectric", "high_k_generic"),
            ("gate_electrode", "metal_gate_generic"),
            ("inner_spacer", "sio2"),
            ("outer_spacer", "sio2"),
        ):
            regions.append({
                "region_id": f"{pol}_{name}",
                "tier": pol,
                "region_type": name,
                "material_id": material,
                "geometry_parameters": deepcopy(tier)
            })
    regions.append({
        "region_id":"inter_tier_dielectric",
        "tier":"shared",
        "region_type":"isolation",
        "material_id":"interlayer_dielectric_generic",
        "thickness_m":geometry.get("inter_tier_dielectric_thickness_m")
    })
    return {
        "schema_version":"0.1.0",
        "geometry_id":geometry.get("geometry_id","unnamed_cfet"),
        "coordinate_system":{"x":"transport","y":"sheet_width","z":"stack_vertical"},
        "overlay_m":deepcopy(geometry.get("overlay_m",{"x":0.0,"y":0.0,"z":0.0})),
        "regions":regions,
        "materials":deepcopy(materials or {}),
        "export_status":"abstract_region_manifest_not_mesh"
    }
