import pytest
from models.tcad.cfet_csg_geometry import build_sheet_gate_csg
from models.tcad.geometry_checks import intersection_volume, axis_clearance
from models.tcad.shared_source_drain_geometry import shared_epitaxy_regions
from models.tcad.inner_spacer_geometry import inner_spacer_regions

def tier():
    return {"polarity":"n","gate_length_m":20e-9,"sheet_width_m":30e-9,
            "sheet_thickness_m":5e-9,"sheet_count":2,"inter_sheet_gap_m":8e-9,
            "gate_eot_m":1e-9,"metal_gate_thickness_m":2e-9,
            "inner_spacer_length_m":3e-9,"source_drain_extension_m":10e-9}

def test_gate_csg_has_channel_dielectric_and_metal():
    regions=build_sheet_gate_csg(tier(),0.0)
    assert [r["role"] for r in regions]==["channel","gate_dielectric","gate_electrode"]

def test_box_overlap_and_clearance():
    a={"bounds_m":{"x":[0,1],"y":[0,1],"z":[0,1]}}
    b={"bounds_m":{"x":[2,3],"y":[0,1],"z":[0,1]}}
    assert intersection_volume(a,b)==0
    assert axis_clearance(a,b,"x")==1

def test_shared_epi_and_spacers():
    t=tier()
    assert len(shared_epitaxy_regions(t,0.0))==2
    assert len(inner_spacer_regions(t,0.0))==2

def test_invalid_gate_dimensions_rejected():
    t=tier(); t["gate_eot_m"]=0
    with pytest.raises(ValueError): build_sheet_gate_csg(t,0.0)
