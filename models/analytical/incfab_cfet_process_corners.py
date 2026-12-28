"""Explicit illustrative process-corner transforms for CompactParams."""
from dataclasses import replace
CORNER_FACTORS={
 "TT":{"vth":1.0,"beta":1.0,"resistance":1.0,"capacitance":1.0},
 "FF":{"vth":0.95,"beta":1.10,"resistance":0.90,"capacitance":1.02},
 "SS":{"vth":1.05,"beta":0.90,"resistance":1.10,"capacitance":0.98},
 "FS":{"vth":0.95,"beta":0.95,"resistance":1.0,"capacitance":1.0},
 "SF":{"vth":1.05,"beta":1.05,"resistance":1.0,"capacitance":1.0}}
def apply_corner(params,corner,factors=None):
    table=CORNER_FACTORS if factors is None else factors
    if corner not in table: raise ValueError("unknown corner")
    f=table[corner]
    result=replace(params,
      vth_n_v=params.vth_n_v*f["vth"],vth_p_abs_v=params.vth_p_abs_v*f["vth"],
      beta_n_a_v2=params.beta_n_a_v2*f["beta"],beta_p_a_v2=params.beta_p_a_v2*f["beta"],
      rsource_n_ohm=params.rsource_n_ohm*f["resistance"],rdrain_n_ohm=params.rdrain_n_ohm*f["resistance"],
      rsource_p_ohm=params.rsource_p_ohm*f["resistance"],rdrain_p_ohm=params.rdrain_p_ohm*f["resistance"],
      cox_n_f=params.cox_n_f*f["capacitance"],cox_p_f=params.cox_p_f*f["capacitance"])
    result.validate(); return result
