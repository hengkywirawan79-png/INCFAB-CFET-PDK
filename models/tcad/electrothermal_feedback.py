"""Outer electrothermal fixed-point loop around a user-supplied electrical evaluator."""
def solve_electrothermal(evaluator, ambient_k, initial_temperature_k=None,
                         tolerance_k=1e-3, max_iter=100, damping=0.3):
    if ambient_k<=0 or tolerance_k<=0 or max_iter<1 or not 0<damping<=1:
        raise ValueError("invalid electrothermal controls")
    t=float(initial_temperature_k if initial_temperature_k is not None else ambient_k)
    if t<=0: raise ValueError("temperature must be positive")
    for i in range(1,max_iter+1):
        result=evaluator(t)
        if not isinstance(result,dict) or "next_temperature_k" not in result:
            raise ValueError("evaluator must return next_temperature_k")
        target=float(result["next_temperature_k"])
        if target<=0: raise ValueError("evaluator returned nonphysical temperature")
        new=t+damping*(target-t); err=abs(new-t); t=new
        if err<tolerance_k:
            return {"temperature_k":t,"electrical_result":result,"converged":True,
                    "iterations":i,"temperature_update_k":err}
    return {"temperature_k":t,"electrical_result":result,"converged":False,
            "iterations":max_iter,"temperature_update_k":err}
