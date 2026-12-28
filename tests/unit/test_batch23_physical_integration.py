from models.layout.cfet_stack_3d import build_stack
from models.layout.tier_alignment import tier_alignment
from models.layout.independent_gate_geometry import gate_envelope,build_independent_gates
from models.layout.shared_sd_3d import shared_sd_region
from models.layout.inner_spacer_3d import make_inner_spacers
from models.layout.conformal_gate_stack import conformal_gate_layers
from models.layout.workfunction_regions import assign_workfunction_regions
from models.layout.physical_consistency import validate_region,overlap_3d
from models.layout.cfet_reference_cell_3d import generate_reference_cell

def test_stack_count_and_tiers():
    s=build_stack(sheet_count=3)
    assert len(s["n_tier"])==3 and len(s["p_tier"])==3
def test_alignment():
    b={"x":[0,10],"y":[0,10],"z":[0,10]}
    assert tier_alignment(b,b,0,0,0)["pass"]
def test_independent_gates():
    a=gate_envelope("GN","GATE_N",(0,10),(0,10),(0,10))
    b=gate_envelope("GP","GATE_P",(0,10),(0,10),(20,30))
    assert build_independent_gates(a,b)["electrically_independent"]
def test_shared_sd_envelope():
    s=build_stack(sheet_count=2)
    r=shared_sd_region("S","source",[x["bounds_nm"] for x in s["n_tier"]],5)
    assert r["sheet_count"]==2
def test_spacers():
    s=build_stack(sheet_count=1)
    r=make_inner_spacers([s["n_tier"][0]["bounds_nm"]],(10,20),2)
    assert len(r)==2
def test_gate_layers():
    s=build_stack(sheet_count=1)
    g=conformal_gate_layers([s["n_tier"][0]["bounds_nm"]],1,2,3)
    assert len(g)==1
def test_workfunction_regions():
    a=gate_envelope("GN","GATE_N",(0,1),(0,1),(0,1))
    b=gate_envelope("GP","GATE_P",(0,1),(0,1),(2,3))
    assert len(assign_workfunction_regions(a,b,4.4,4.8))==2
def test_region_overlap():
    a={"name":"a","layer":"A","bounds_nm":{"x":[0,2],"y":[0,2],"z":[0,2]}}
    b={"name":"b","layer":"B","bounds_nm":{"x":[1,3],"y":[1,3],"z":[1,3]}}
    assert validate_region(a) and overlap_3d(a,b)
def test_integrated_reference_cell():
    c=generate_reference_cell()
    assert c["regions_valid"] and c["mask_ready"] is False
