"""Gummel iteration for supplied 3-D Poisson/electron/hole subsolvers."""
import numpy as np
def solve_gummel_3d(initial,solve_poisson,solve_electrons,solve_holes,tolerance=1e-6,max_iterations=100,damping=0.5):
    required=("potential_v","electron_m3","hole_m3")
    if any(k not in initial for k in required): raise ValueError("initial state missing required arrays")
    if tolerance<=0 or max_iterations<1 or not 0<damping<=1: raise ValueError("invalid iteration controls")
    state={k:np.asarray(initial[k],float).copy() for k in required}
    if len({v.shape for v in state.values()})!=1: raise ValueError("state arrays must have matching shapes")
    for it in range(1,max_iterations+1):
        old={k:v.copy() for k,v in state.items()}
        for key,solver in (("potential_v",solve_poisson),("electron_m3",solve_electrons),("hole_m3",solve_holes)):
            candidate=np.asarray(solver(state),float)
            if candidate.shape!=state[key].shape: raise ValueError("subsolver returned wrong shape for "+key)
            if key!="potential_v" and np.any(candidate<0): raise ValueError("carrier solver returned negative density")
            state[key]=old[key]+damping*(candidate-old[key])
        update=max(float(np.max(np.abs(state[k]-old[k])/np.maximum(np.abs(state[k]),1.0))) for k in required)
        if update<tolerance: return state,{"converged":True,"iterations":it,"relative_update":update}
    return state,{"converged":False,"iterations":max_iterations,"relative_update":update}
