"""Sparse finite-difference Jacobian with optional structural sparsity pattern."""
import numpy as np
from scipy.sparse import coo_matrix
def sparse_finite_difference_jacobian(residual,state,relative_step=1e-6,sparsity_pattern=None):
    x=np.asarray(state,float).ravel()
    if relative_step<=0: raise ValueError("relative_step must be positive")
    f0=np.asarray(residual(x),float).ravel(); m,n=f0.size,x.size
    if sparsity_pattern is None: pattern=np.ones((m,n),dtype=bool)
    else:
        pattern=np.asarray(sparsity_pattern,dtype=bool)
        if pattern.shape!=(m,n): raise ValueError("sparsity pattern shape mismatch")
    rows=[]; cols=[]; vals=[]
    for j in range(n):
        affected=np.flatnonzero(pattern[:,j])
        if not affected.size: continue
        h=relative_step*max(1.0,abs(x[j])); xp=x.copy(); xm=x.copy(); xp[j]+=h; xm[j]-=h
        fp=np.asarray(residual(xp),float).ravel(); fm=np.asarray(residual(xm),float).ravel()
        if fp.size!=m or fm.size!=m: raise ValueError("residual dimension changed")
        derivative=(fp[affected]-fm[affected])/(2*h)
        nz=np.flatnonzero(derivative)
        rows.extend(affected[nz].tolist()); cols.extend([j]*len(nz)); vals.extend(derivative[nz].tolist())
    return coo_matrix((vals,(rows,cols)),shape=(m,n)).tocsr()
