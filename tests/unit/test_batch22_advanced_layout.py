from models.layout.polygon import validate_polygon,polygon_bbox,polygon_to_gds_xy
from models.layout.gdsii_hierarchy import encode_sref,encode_aref
from models.layout.gdsii_inspect import inspect_gds
from models.layout.cfet_3d_coordinates import transform_point,place_tiers
from models.layout.gaa_geometry import gate_wrap_envelope
from models.layout.shared_sd_geometry import shared_source_drain
from models.layout.intertier_dielectric import dielectric_slab,check_vertical_clearance
from models.layout.connectivity_graph import build_connectivity,connected_components

def test_polygon():
    p=validate_polygon([(0,0),(4,0),(4,3),(0,3)])
    assert polygon_bbox(p)==(0,0,4,3) and len(polygon_to_gds_xy(p))==10
def test_hierarchy_elements():
    s=encode_sref("LEAF",(0,0)); a=encode_aref("LEAF",(0,0),(20,0),(0,20),2,3)
    assert inspect_gds(s)["record_count"]==4
    assert inspect_gds(a)["record_count"]==5
def test_3d_transform():
    assert transform_point((1,2,3),(10,0,1))==(11.0,2.0,4.0)
def test_tier_placement():
    placed=place_tiers([{"vertices_3d":[(0,0,0)]}],[{"vertices_3d":[(0,0,0)]}],p_origin=(0,0,20))
    assert placed["p_tier"][0]["vertices_3d"][0][2]==20
def test_gate_envelope():
    g=gate_wrap_envelope(8,4,1,2)
    assert g["outer_gate_envelope"][1][0]==7.0
def test_shared_sd():
    r=shared_source_drain(3,8,2,5,10)
    assert r["z_extent_nm"]==[-6.0,6.0]
def test_dielectric():
    d=dielectric_slab(10,8,4,3)
    assert check_vertical_clearance(4,7,3)["pass"]
def test_connectivity():
    g=build_connectivity([{"name":"S"},{"name":"D"},{"name":"G"}],[{"a":"S","b":"D"}])
    assert connected_components(g)==[["D","S"],["G"]]
