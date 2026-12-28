"""Explicit outer-loop driver for a user-supplied 3-D CFET residual evaluator."""
def solve_dc_3d(evaluator,initial_state,max_iterations=50,tolerance=1e-8,damping=0.5):
    if max_iterations<1 or tolerance<=0 or not 0<damping<=1: raise ValueError("invalid solver controls")
    state=initial_state
    for iteration in range(1,max_iterations+1):
        result=evaluator(state)
        if not isinstance(result,dict) or "residual" not in result or "correction" not in result:
            raise ValueError("evaluator must return residual and correction")
        residual=float(result["residual"])
        if residual<0: raise ValueError("residual norm must be nonnegative")
        correction=result["correction"]
        if hasattr(state,"shape"):
            import numpy as np
            candidate=state+damping*np.asarray(correction)
        else: candidate=state+damping*correction
        state=candidate
        if residual<=tolerance:
            return {"state":state,"converged":True,"iterations":iteration,"residual_norm":residual}
    return {"state":state,"converged":False,"iterations":max_iterations,"residual_norm":residual}
