from models.layout.gdsii_writer import write_gds
from models.layout.gdsii_inspect import inspect_gds
from models.layout.layer_map import DEFAULT_LAYER_MAP,validate_layer_map
from models.layout.gdsii_cells import gate_cell,source_drain_contact_cell
from models.layout.via_interconnect_cells import via_cell
from models.layout.hierarchical_assembly import assemble
def test_layer_map(): assert validate_layer_map(DEFAULT_LAYER_MAP)
def test_gds_stream():
    data=write_gds("TEST",[{"layer":"GATE","x1":0,"y1":0,"x2":12,"y2":30}],DEFAULT_LAYER_MAP)
    result=inspect_gds(data)
    assert result["valid_record_framing"] and result["boundary_count"]==1
def test_cell_builders():
    assert gate_cell()["rectangles"][0]["layer"]=="GATE"
    assert source_drain_contact_cell()["name"]=="CFET_SD_CONTACT"
    assert via_cell()["rectangles"][0]["layer"]=="VIA"
def test_hierarchy_manifest():
    result=assemble("TOP",{"TOP":{},"LEAF":{}},[{"cell":"LEAF","origin_nm":[0,0]}])
    assert result["hierarchical"] and not result["binary_sref_export"]
def test_unmapped_layer_rejected():
    try: write_gds("TEST",[{"layer":"BAD","x1":0,"y1":0,"x2":1,"y2":1}],DEFAULT_LAYER_MAP)
    except ValueError: return
    assert False
