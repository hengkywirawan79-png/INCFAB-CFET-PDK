"""Integrated abstract CFET reference-cell assembly."""
from models.layout.cfet_stack_3d import build_stack
from models.layout.shared_sd_3d import shared_sd_region
from models.layout.inner_spacer_3d import make_inner_spacers
from models.layout.independent_gate_geometry import gate_envelope,build_independent_gates
from models.layout.conformal_gate_stack import conformal_gate_layers
from models.layout.workfunction_regions import assign_workfunction_regions
from models.layout.physical_consistency import validate_region

def generate_reference_cell(sheet_count=3,sheet_width_nm=8.0,sheet_thickness_nm=4.0,
 sheet_length_nm=30.0,vertical_pitch_nm=10.0,n_center_z_nm=0.0,p_center_z_nm=30.0,
 gate_length_nm=12.0,spacer_nm=4.0,dielectric_nm=1.0,metal_nm=2.0,gate_fill_nm=3.0,
 n_workfunction_ev=4.4,p_workfunction_ev=4.8):
    stack=build_stack(sheet_count,sheet_width_nm,sheet_thickness_nm,sheet_length_nm,
                      vertical_pitch_nm,n_center_z_nm,p_center_z_nm)
    all_sheets=stack["n_tier"]+stack["p_tier"]
    sheet_bounds=[r["bounds_nm"] for r in all_sheets]
    gate_x=( (sheet_length_nm-gate_length_nm)/2,(sheet_length_nm+gate_length_nm)/2 )
    n_gate=gate_envelope("N_GATE","GATE_N",(gate_x[0],gate_x[1]),
      (-sheet_width_nm/2-metal_nm-dielectric_nm,sheet_width_nm/2+metal_nm+dielectric_nm),
      (n_center_z_nm-(sheet_count-1)*vertical_pitch_nm/2-sheet_thickness_nm/2-metal_nm-dielectric_nm,
       n_center_z_nm+(sheet_count-1)*vertical_pitch_nm/2+sheet_thickness_nm/2+metal_nm+dielectric_nm))
    p_gate=gate_envelope("P_GATE","GATE_P",(gate_x[0],gate_x[1]),
      (-sheet_width_nm/2-metal_nm-dielectric_nm,sheet_width_nm/2+metal_nm+dielectric_nm),
      (p_center_z_nm-(sheet_count-1)*vertical_pitch_nm/2-sheet_thickness_nm/2-metal_nm-dielectric_nm,
       p_center_z_nm+(sheet_count-1)*vertical_pitch_nm/2+sheet_thickness_nm/2+metal_nm+dielectric_nm))
    gates=build_independent_gates(n_gate,p_gate)
    sd=[shared_sd_region("N_SOURCE","source",[r["bounds_nm"] for r in stack["n_tier"]],sheet_length_nm/4),
        shared_sd_region("N_DRAIN","drain",[r["bounds_nm"] for r in stack["n_tier"]],sheet_length_nm/4),
        shared_sd_region("P_SOURCE","source",[r["bounds_nm"] for r in stack["p_tier"]],sheet_length_nm/4),
        shared_sd_region("P_DRAIN","drain",[r["bounds_nm"] for r in stack["p_tier"]],sheet_length_nm/4)]
    spacers=make_inner_spacers(sheet_bounds,gate_x,spacer_nm)
    gate_layers=conformal_gate_layers(sheet_bounds,dielectric_nm,metal_nm,gate_fill_nm)
    wf=assign_workfunction_regions(n_gate,p_gate,n_workfunction_ev,p_workfunction_ev)
    regions=all_sheets+sd+spacers
    for r in regions: validate_region(r)
    return {"cell":"INCFAB_CFET_REF_3D","units":"nm","stack":stack,"gates":gates,
      "shared_source_drain":sd,"inner_spacers":spacers,"gate_layer_envelopes":gate_layers,
      "workfunction_regions":wf,"regions_valid":True,"geometry_status":"research_abstract",
      "mask_ready":False}
