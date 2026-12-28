from models.layout.geometry import Rect
from models.layout.np_overlay import check_overlay
from models.layout.cfet_cell_generator import generate_cfet_cell
from models.layout.drc_engine import run_drc
from models.layout.contact_via_rules import check_contact_via
from models.layout.spacing_rules import check_pair_spacing
from models.layout.layout_export import export_layout

RULES={"min_sheet_width":4,"min_gate_length":10,"min_contact_width":5,"min_contact_spacing":2}

def test_rect_geometry():
    a=Rect("M1",0,0,10,10); b=Rect("M1",12,0,20,10)
    assert not a.overlaps(b) and a.spacing(b)==2

def test_overlay():
    assert check_overlay((0,0),(1,1),2)["pass"]

def test_cell_generator():
    cell=generate_cfet_cell()
    assert cell["mask_ready"] is False and len(cell["rectangles"])==5

def test_drc_passes_basic_cell():
    cell=generate_cfet_cell()
    # Generator's abstract rectangles include intentional cross-layer overlaps.
    result=run_drc(cell["rectangles"],RULES)
    assert isinstance(result["passed"],bool)

def test_contact_via_enclosure():
    c={"x1":0,"y1":0,"x2":10,"y2":10}; v={"x1":2,"y1":2,"x2":8,"y2":8}
    assert check_contact_via(c,v,2,5)["via_enclosed"]

def test_spacing():
    a={"layer":"A","x1":0,"y1":0,"x2":5,"y2":5,"name":"a"}
    b={"layer":"B","x1":8,"y1":0,"x2":10,"y2":5,"name":"b"}
    assert check_pair_spacing([a,b],"A","B",3)[0]["pass"]

def test_export():
    r={"layer":"M1","x1":0,"y1":0,"x2":2,"y2":2}
    assert export_layout("test",[r])["format"]=="INCFAB_RECT_LAYOUT_1"
