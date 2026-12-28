"""Dynamic terminal displacement currents from the numerical charge Jacobian."""
from models.analytical.incfab_cfet_terminal_charge import capacitance_matrix,TERMINALS
def displacement_currents(params,device,bias,voltage_rates_v_s,step_v=1e-5):
    if any(k not in voltage_rates_v_s for k in TERMINALS): raise ValueError("voltage rates require g,d,s,b")
    c=capacitance_matrix(params,device,bias,step_v)
    return {row:sum(c[i][j]*float(voltage_rates_v_s[col]) for j,col in enumerate(TERMINALS))
            for i,row in enumerate(TERMINALS)}
def transient_terminal_currents(params,device,bias,voltage_rates_v_s,conduction_current_a,step_v=1e-5):
    displacement=displacement_currents(params,device,bias,voltage_rates_v_s,step_v)
    out=dict(displacement)
    out["d"]+=float(conduction_current_a); out["s"]-=float(conduction_current_a)
    out["kcl_residual_a"]=sum(out.values())
    return out
