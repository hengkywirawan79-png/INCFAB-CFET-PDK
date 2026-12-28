"""First-order compact-model self-heating wrapper for N/P CFET branches."""
from models.analytical.incfab_cfet_compact import evaluate
def evaluate_electrothermal(params,vgn,vdn,vgp,vdp,thermal_resistance_k_w,
                            ambient_temp_k=300.0,max_iterations=50,tolerance_k=1e-5):
    if thermal_resistance_k_w<0 or ambient_temp_k<=0 or max_iterations<1 or tolerance_k<=0:
        raise ValueError("invalid electrothermal parameters")
    temp=float(ambient_temp_k); result=None
    for it in range(1,max_iterations+1):
        result=evaluate(params,vgn,vdn,vgp,vdp,temp)
        power=abs(float(vdn)*result["i_n_a"])+abs(float(vdp)*result["i_p_a"])
        target=ambient_temp_k+thermal_resistance_k_w*power
        updated=0.5*temp+0.5*target
        if abs(updated-temp)<tolerance_k:
            return {"currents":result,"temperature_k":updated,"power_w":power,
                    "temperature_rise_k":updated-ambient_temp_k,"converged":True,"iterations":it}
        temp=updated
    return {"currents":result,"temperature_k":temp,"power_w":power,
            "temperature_rise_k":temp-ambient_temp_k,"converged":False,"iterations":max_iterations}
