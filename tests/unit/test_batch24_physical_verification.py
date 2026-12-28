from models.layout.solid_checks_3d import intersection_volume,minimum_clearance,check_no_overlap
from models.layout.gate_isolation import check_gate_isolation
from models.layout.channel_sd_clearance import check_channel_sd
from models.layout.gate_thickness_metrics import summarize_gate_layers
from models.layout.spacer_metrics import check_spacers
from models.layout.overlay_monte_carlo import sample_overlay
from models.layout.geometry_extraction import extract_layout
from models.layout.mesh_region_export import export_mesh_regions
from models.layout.physical_verification_report import build_report

def box(name,layer,x,y,z):
    return {"name":name,"layer":layer,"bounds_nm":{"x":x,"y":y,"z":z}}
def test_intersection_and_clearance():
    a=box("a","A",[0,2],[0,2],[0,2]); b=box("b","B",[1,3],[1,3],[1,3])
    assert intersection_volume(a,b)==1 and minimum_clearance(a,b)==0
def test_forbidden_overlap():
    a=box("a","N",[0,2],[0,2],[0,2]); b=box("b","P",[1,3],[1,3],[1,3])
    assert not check_no_overlap([a,b],[("N","P")])["passed"]
def test_gate_isolation():
    a=box("n","GN",[0,1],[0,1],[0,1]); b=box("p","GP",[0,1],[0,1],[3,4])
    assert check_gate_isolation(a,b,2)["geometric_isolation_pass"]
def test_channel_sd_clearance():
    c=box("c","ACTIVE",[0,2],[0,2],[0,2]); s=box("s","SD",[3,4],[0,2],[0,2]); d=box("d","SD",[5,6],[0,2],[0,2])
    assert check_channel_sd(c,s,d,1)["pass"]
def test_gate_shell_metrics():
    def b(v): return {"x":[-v,v],"y":[-v,v],"z":[-v,v]}
    r={"channel":b(2),"gate_dielectric_envelope":b(3),"workfunction_metal_envelope":b(4),"gate_fill_envelope":b(5)}
    assert summarize_gate_layers(r)["dielectric_shell_nm"]["x"]["lower_nm"]==1
def test_spacer_metrics():
    r=box("sp","SP",[0,3],[0,4],[0,5])
    assert check_spacers([r],3,0)["passed"]
def test_overlay_seed_reproducible():
    a=sample_overlay(100,0.5,0.5,2,seed=7); b=sample_overlay(100,0.5,0.5,2,seed=7)
    assert a==b
def test_extraction_and_mesh_manifest():
    r=box("r","ACTIVE",[0,2],[0,3],[0,4])
    assert extract_layout([r])["regions"][0]["bbox_volume_nm3"]==24
    assert export_mesh_regions([r])["mesh_generated"] is False
def test_report():
    report=build_report("cell",{"geometry":{"passed":True}})
    assert report["overall_geometry_pass"]
