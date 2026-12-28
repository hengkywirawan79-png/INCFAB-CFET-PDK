"""Four-terminal-per-tier DC terminal-current interface for stacked CFET."""
from models.analytical.incfab_cfet_compact import evaluate
_TERMS=("g","d","s","b")
def evaluate_multiterminal(params,bias,temperature_k=300.0):
    required=("vgn","vdn","vsn","vbn","vgp","vdp","vsp","vbp")
    if any(k not in bias for k in required): raise ValueError("bias requires all N/P g,d,s,b terminal voltages")
    # The reference compact model is source-referenced; body bias is not yet physical.
    r=evaluate(params,bias["vgn"]-bias["vsn"],bias["vdn"]-bias["vsn"],
               bias["vgp"]-bias["vsp"],bias["vdp"]-bias["vsp"],temperature_k)
    out={}
    for tier,current in (("n",r["i_n_a"]),("p",r["i_p_a"])):
        out[tier]={"g_a":0.0,"d_a":current,"s_a":-current,"b_a":0.0}
        out[tier]["kcl_residual_a"]=sum(out[tier].values())
    return {"n_tier":out["n"],"p_tier":out["p"],
            "total_supply_current_a":r["i_n_a"]+r["i_p_a"],
            "body_effect_status":"not_modelled","gate_dc_leakage_status":"not_modelled"}
