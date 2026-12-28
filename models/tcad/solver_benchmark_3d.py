"""Small deterministic nonlinear benchmark problems for solver regression."""
import numpy as np
def diode_like_residual(state):
    x=np.asarray(state,float)
    if x.shape!=(2,): raise ValueError("benchmark state must have two elements")
    return np.array([x[0]**2+x[1]-5.0,x[0]+x[1]**2-5.0])
def diode_like_solution_reference():
    # Symmetric positive root of x^2 + x - 5 = 0.
    root=(-1.0+np.sqrt(21.0))/2.0
    return np.array([root,root])
def benchmark_report(solution):
    x=np.asarray(solution,float); ref=diode_like_solution_reference()
    return {"solution":x.tolist(),"reference":ref.tolist(),
            "absolute_error_inf":float(np.linalg.norm(x-ref,np.inf)),
            "residual_inf":float(np.linalg.norm(diode_like_residual(x),np.inf))}
