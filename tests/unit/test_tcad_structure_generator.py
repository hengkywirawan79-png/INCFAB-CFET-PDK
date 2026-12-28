import pytest
from models.tcad.cfet_structure_generator import build_region_manifest

def geometry():
    tier={"gate_length_m":20e-9,"sheet_width_m":30e-9,"sheet_thickness_m":5e-9,
          "sheet_count":2,"inter_sheet_gap_m":10e-9,"polarity":"n"}
    p=dict(tier); p["polarity"]="p"
    return {"geometry_id":"test","tiers":[tier,p],"inter_tier_dielectric_thickness_m":10e-9}

def test_manifest_has_both_tiers_and_is_abstract():
    result=build_region_manifest(geometry())
    assert {r["tier"] for r in result["regions"]}=={"n","p","shared"}
    assert result["export_status"]=="abstract_region_manifest_not_mesh"

def test_rejects_missing_tier():
    g=geometry(); g["tiers"]=g["tiers"][:1]
    with pytest.raises(ValueError):
        build_region_manifest(g)

def test_rejects_duplicate_polarity():
    g=geometry(); g["tiers"][1]["polarity"]="n"
    with pytest.raises(ValueError):
        build_region_manifest(g)
