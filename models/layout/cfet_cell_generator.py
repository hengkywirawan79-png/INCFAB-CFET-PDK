"""Parameterized abstract CFET layout-cell generator; not mask-ready GDS."""
from models.layout.geometry import Rect

def generate_cfet_cell(sheet_width_nm=8.0,sheet_length_nm=30.0,gate_length_nm=12.0,
                       contact_width_nm=6.0,gate_pitch_nm=28.0,sd_extension_nm=8.0):
    vals=(sheet_width_nm,sheet_length_nm,gate_length_nm,contact_width_nm,gate_pitch_nm,sd_extension_nm)
    if any(v<=0 for v in vals) or gate_length_nm>sheet_length_nm:
        raise ValueError("invalid CFET cell dimensions")
    cx=sheet_length_nm/2; gx1=cx-gate_length_nm/2; gx2=cx+gate_length_nm/2
    y0=0.0; y1=sheet_width_nm
    rects=[
      Rect("ACTIVE_N",0,y0,sheet_length_nm,y1,"n_sheet"),
      Rect("ACTIVE_P",0,y0+gate_pitch_nm,sheet_length_nm,y1+gate_pitch_nm,"p_sheet"),
      Rect("GATE",gx1,-sd_extension_nm,gx2,y1+gate_pitch_nm+sd_extension_nm,"shared_gate_projection"),
      Rect("CONTACT_N",0,y0,contact_width_nm,y1,"n_contact"),
      Rect("CONTACT_P",0,y0+gate_pitch_nm,contact_width_nm,y1+gate_pitch_nm,"p_contact")
    ]
    for r in rects:r.validate()
    return {"cell":"CFET_ABSTRACT_1X","units":"nm","mask_ready":False,
            "parameters":{"sheet_width_nm":sheet_width_nm,"sheet_length_nm":sheet_length_nm,
                          "gate_length_nm":gate_length_nm,"contact_width_nm":contact_width_nm,
                          "gate_pitch_nm":gate_pitch_nm,"sd_extension_nm":sd_extension_nm},
            "rectangles":[r.__dict__ for r in rects]}
