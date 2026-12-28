"""Sparse linear-system backend with residual diagnostics."""
import numpy as np
from scipy.sparse import issparse
from scipy.sparse.linalg import spsolve
def solve_sparse_system(matrix,rhs,residual_tolerance=1e-7):
    b=np.asarray(rhs,float).ravel()
    if not issparse(matrix) or matrix.shape!=(b.size,b.size): raise ValueError("matrix must be square sparse matrix matching rhs")
    if residual_tolerance<=0: raise ValueError("residual_tolerance must be positive")
    x=np.asarray(spsolve(matrix.tocsc(),b),float)
    if not np.all(np.isfinite(x)): raise FloatingPointError("sparse solve returned non-finite values")
    rel=float(np.linalg.norm(matrix@x-b)/max(np.linalg.norm(b),1.0))
    if rel>residual_tolerance: raise RuntimeError("linear solve residual exceeds tolerance: %.3e"%rel)
    return x,{"relative_linear_residual":rel,"backend":"scipy.sparse.linalg.spsolve"}
