"""Finite-difference Jacobian builder; dense first, optional CSR conversion."""
import numpy as np
def finite_difference_jacobian(residual,state,relative_step=1e-6):
    x=np.asarray(state,float).ravel()
    if relative_step<=0: raise ValueError("relative_step must be positive")
    f0=np.asarray(residual(x),float).ravel()
    J=np.empty((f0.size,x.size))
    for j in range(x.size):
        h=relative_step*max(1.0,abs(x[j])); xp=x.copy(); xm=x.copy(); xp[j]+=h; xm[j]-=h
        J[:,j]=(np.asarray(residual(xp),float).ravel()-np.asarray(residual(xm),float).ravel())/(2*h)
    return J
def jacobian_to_csr(jacobian,drop_tolerance=0.0):
    from scipy.sparse import csr_matrix
    a=np.asarray(jacobian,float)
    if a.ndim!=2 or drop_tolerance<0: raise ValueError("invalid Jacobian or drop tolerance")
    if drop_tolerance: a=np.where(np.abs(a)>drop_tolerance,a,0.0)
    return csr_matrix(a)
