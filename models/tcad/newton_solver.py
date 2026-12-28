"""Damped Newton solver for small research residual systems."""
import numpy as np

def newton_solve(residual, initial, jacobian=None, tolerance=1e-9, max_iter=50, damping=1.0):
    x=np.asarray(initial,dtype=float).copy()
    if tolerance<=0 or max_iter<1 or not 0<damping<=1: raise ValueError("invalid solver controls")
    for it in range(max_iter):
        r=np.asarray(residual(x),float)
        if r.shape != x.shape: raise ValueError("residual must match state shape")
        norm=float(np.linalg.norm(r,np.inf))
        if norm<tolerance: return x, {"converged":True,"iterations":it,"residual_inf":norm}
        if jacobian is None:
            J=np.empty((x.size,x.size)); h=1e-7
            for k in range(x.size):
                xp=x.copy(); xp[k]+=h
                J[:,k]=(np.asarray(residual(xp))-r)/h
        else: J=np.asarray(jacobian(x),float)
        step=np.linalg.solve(J,-r)
        x=x+damping*step
    r=np.asarray(residual(x),float)
    return x, {"converged":False,"iterations":max_iter,"residual_inf":float(np.linalg.norm(r,np.inf))}
