"""Build named 3-D region records from the abstract CFET reference cell."""
from models.layout.cfet_reference_cell_3d import generate_reference_cell
from models.tcad.box_boolean import validate_box
def build_cfet_solids(**parameters):
    cell=generate_reference_cell(**parameters); solids=[]
    def add(r,material):
        item={"name":r["name"],"bounds_nm":r["bounds_nm"],"layer":r.get("layer"),"material":material,"source":"reference_cell"}
        validate_box(item); solids.append(item)
    for tier,kind in (("n_tier","silicon_n"),("p_tier","silicon_p")):
        for r in cell["stack"][tier]: add(r,kind)
    for r in cell["shared_source_drain"]: add(r,"source_drain_epitaxy_placeholder")
    for r in cell["inner_spacers"]: add(r,"spacer_placeholder")
    for key,material in (("n_gate","gate_metal_n_placeholder"),("p_gate","gate_metal_p_placeholder")): add(cell["gates"][key],material)
    return {"geometry_id":cell["cell"],"units":"nm","regions":solids,"status":"axis_aligned_regions_only","mask_ready":False}
