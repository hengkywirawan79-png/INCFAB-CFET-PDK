"""Map illustrative N/P JSON model cards into reduced-order CompactParams.

Geometry-derived beta is a first-order estimate only. Card provenance is
preserved; uncalibrated example cards must never be treated as process data.
"""
import json
from dataclasses import asdict
from models.analytical.incfab_cfet_compact import CompactParams
def params_from_cards(n_card,p_card):
    n=n_card if isinstance(n_card,dict) else json.load(open(n_card,encoding="utf-8"))
    p=p_card if isinstance(p_card,dict) else json.load(open(p_card,encoding="utf-8"))
    if n.get("polarity")!="n" or p.get("polarity")!="p": raise ValueError("N and P cards have incorrect polarity")
    def branch(card):
        g=card["geometry"]; e=card["electrical"]
        length=float(g["gate_length_m"]); width=float(g["nanosheet_width_m"])*int(g["stack_count"])
        mu=float(e["mobility_m2_vs"]); cox_area=float(e["cox_f_m2"])
        if min(length,width,mu,cox_area)<=0: raise ValueError("card geometry and mobility/cox must be positive")
        beta=mu*cox_area*width/length
        return e,beta
    en,bn=branch(n); ep,bp=branch(p)
    tn=float(n["temperature"]["nominal_k"]); tp=float(p["temperature"]["nominal_k"])
    if abs(tn-tp)>1e-9: raise ValueError("N/P nominal temperatures must match")
    result=CompactParams(vth_n_v=abs(float(en["vth_v"])),vth_p_abs_v=abs(float(ep["vth_v"])),
        beta_n_a_v2=bn,beta_p_a_v2=bp,nominal_temp_k=tn,
        rsource_n_ohm=float(en.get("series_resistance_ohm",0))/2,
        rdrain_n_ohm=float(en.get("series_resistance_ohm",0))/2,
        rsource_p_ohm=float(ep.get("series_resistance_ohm",0))/2,
        rdrain_p_ohm=float(ep.get("series_resistance_ohm",0))/2,
        cox_n_f=float(en["cox_f_m2"])*float(n["geometry"]["gate_length_m"])*float(n["geometry"]["nanosheet_width_m"])*int(n["geometry"]["stack_count"]),
        cox_p_f=float(ep["cox_f_m2"])*float(p["geometry"]["gate_length_m"])*float(p["geometry"]["nanosheet_width_m"])*int(p["geometry"]["stack_count"]))
    result.validate()
    provenance={"n":n.get("provenance",{}),"p":p.get("provenance",{}),"mapping":"first_order_geometry_beta"}
    return result,provenance
def params_as_dict(params):
    return asdict(params)
