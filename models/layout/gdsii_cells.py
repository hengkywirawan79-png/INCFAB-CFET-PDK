"""Reusable abstract CFET layout cell constructors."""
from models.layout.cfet_cell_generator import generate_cfet_cell
def nanosheet_pair_cell(sheet_width_nm=8.0,sheet_length_nm=30.0,tier_pitch_nm=28.0):
    base=generate_cfet_cell(sheet_width_nm=sheet_width_nm,sheet_length_nm=sheet_length_nm,gate_pitch_nm=tier_pitch_nm)
    return {"name":"CFET_NANOSHEET_PAIR","rectangles":base["rectangles"],"mask_ready":False}
def gate_cell(length_nm=12.0,width_nm=36.0):
    if length_nm<=0 or width_nm<=0: raise ValueError("dimensions must be positive")
    return {"name":"CFET_GATE","rectangles":[{"layer":"GATE","x1":0.0,"y1":0.0,"x2":float(length_nm),"y2":float(width_nm),"name":"gate"}],"mask_ready":False}
def source_drain_contact_cell(width_nm=6.0,height_nm=8.0,layer="CONTACT_N"):
    if width_nm<=0 or height_nm<=0: raise ValueError("dimensions must be positive")
    return {"name":"CFET_SD_CONTACT","rectangles":[{"layer":layer,"x1":0.0,"y1":0.0,"x2":float(width_nm),"y2":float(height_nm),"name":"sd_contact"}],"mask_ready":False}
