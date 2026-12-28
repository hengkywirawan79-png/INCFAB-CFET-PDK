"""Damped sparse Newton solver with Armijo backtracking and positivity bounds."""
import numpy as np
from scipy.sparse import csr_matrix,issparse
from models.tcad.sparse_jacobian_3d import sparse_finite_difference_jacobian
from models.tcad.sparse_linear_solver import solve_sparse_system
def solve_sparse_newton(residual,initial_state,jacobian=None,sparsity_pattern=None,
                        positive_indices=(),tolerance=1e-8,max_iterations=40,
                        max_backtracks=16,armijo=1e-4,min_step=1e-8):
    x=np.asarray(initial_state,float).ravel().copy()
    if tolerance<=0 or max_iterations<1 or max_backtracks<1 or not 0<armijo<1 or min_step<=0:
        raise ValueError("invalid Newton controls")
    pos=np.asarray(tuple(positive_indices),int)
    if pos.size and (np.any(pos<0) or np.any(pos>=x.size)): raise ValueError("positive index out of range")
    if pos.size and np.any(x[pos]<0): raise ValueError("initial positive-constrained state is negative")
    for it in range(max_iterations+1):
        r=np.asarray(residual(x),float).ravel()
        if r.size!=x.size or not np.all(np.isfinite(r)): raise ValueError("residual must be finite and match state size")
        norm=float(np.linalg.norm(r,np.inf))
        if norm<tolerance: return x,{"converged":True,"iterations":it,"residual_inf":norm,"step_scale":0.0}
        if it==max_iterations: break
        J=(jacobian(x) if jacobian is not None else sparse_finite_difference_jacobian(residual,x,sparsity_pattern=sparsity_pattern))
        if not issparse(J): J=csr_matrix(np.asarray(J,float))
        if J.shape!=(x.size,x.size): raise ValueError("Jacobian must be square and match state")
        step,linear=solve_sparse_system(J,-r,residual_tolerance=1e-5)
        alpha=1.0; accepted=False; base=float(np.linalg.norm(r))
        for _ in range(max_backtracks):
            candidate=x+alpha*step
            if pos.size and np.any(candidate[pos]<0):
                alpha*=0.5
                if alpha<min_step: break
                continue
            rc=np.asarray(residual(candidate),float).ravel()
            if np.all(np.isfinite(rc)) and np.linalg.norm(rc)<=(1-armijo*alpha)*base:
                x=candidate; accepted=True; break
            alpha*=0.5
            if alpha<min_step: break
        if not accepted:
            return x,{"converged":False,"iterations":it+1,"residual_inf":norm,"failure":"line_search_failed","linear":linear}
    r=np.asarray(residual(x),float).ravel()
    return x,{"converged":False,"iterations":max_iterations,"residual_inf":float(np.linalg.norm(r,np.inf)),"failure":"iteration_limit"}
