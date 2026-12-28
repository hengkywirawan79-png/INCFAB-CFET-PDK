import pytest
from models.tcad.cfet_3d_primitives import generate_primitives

def sample():
    base={"gate_length_m":20e-9,"sheet_width_m":30e-9,"sheet_thickness_m":5e-9,
          "sheet_count":2,"inter_sheet_gap_m":8e-9,"source_drain_extension_m":10e-9,
          "gate_eot_m":1e-9,"metal_gate_thickness_m":2e-9}
    n=dict(base,polarity="n"); p=dict(base,polarity="p")
    return {"geometry_id":"unit","tiers":[n,p],"inter_tier_dielectric_thickness_m":12e-9}

def test_generates_n_and_p_primitives():
    result=generate_primitives(sample())
    assert len(result["primitives"])>0
    assert {p["tier"] for p in result["primitives"]}=={"n","p"}

def test_all_boxes_have_positive_extent():
    for p in generate_primitives(sample())["primitives"]:
        for axis in ("x","y","z"):
            lo,hi=p["bounds_m"][axis]
            assert hi>lo

def test_rejects_missing_intertier_spacing():
    g=sample(); g.pop("inter_tier_dielectric_thickness_m")
    with pytest.raises(ValueError): generate_primitives(g)
