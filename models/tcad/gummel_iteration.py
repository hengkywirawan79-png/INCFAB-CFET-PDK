"""Damped Gummel fixed-point driver with user-supplied subproblem solvers."""
import numpy as np

def gummel_iterate(initial, solve_poisson, solve_electrons, solve_holes,
                   tolerance=1e-7, max_iter=100, damping=1.0):
    state={k:np.asarray(v,float).copy() for k,v in initial.items()}
    required={"potential","electron_density","hole_density"}
    if set(state)!=required: raise ValueError("initial state requires potential, electron_density, hole_density")
    if tolerance<=0 or max_iter<1 or not 0<damping<=1: raise ValueError("invalid iteration controls")
    for iteration in range(1,max_iter+1):
        old={k:v.copy() for k,v in state.items()}
        phi=np.asarray(solve_poisson(state),float)
        state["potential"]=old["potential"]+damping*(phi-old["potential"])
        n=np.asarray(solve_electrons(state),float)
        state["electron_density"]=old["electron_density"]+damping*(n-old["electron_density"])
        p=np.asarray(solve_holes(state),float)
        state["hole_density"]=old["hole_density"]+damping*(p-old["hole_density"])
        if any(state[k].shape!=old[k].shape for k in required): raise ValueError("subsolver changed state shape")
        err=max(float(np.max(np.abs(state[k]-old[k])/np.maximum(1.0,np.abs(state[k])))) for k in required)
        if err<tolerance: return state,{"converged":True,"iterations":iteration,"relative_update":err}
    return state,{"converged":False,"iterations":max_iter,"relative_update":err}
