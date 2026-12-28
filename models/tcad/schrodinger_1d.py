"""1-D effective-mass Schrodinger eigenproblem using finite differences.

Potential energy is eV, coordinate is metres, effective mass is m*/m0.
Returns eigenvalues in eV and eigenvectors normalized on the discrete grid.
"""
import numpy as np
HBAR=1.054571817e-34
M0=9.1093837015e-31
Q=1.602176634e-19

def solve_schrodinger_1d(x_m, potential_ev, effective_mass_ratio, states=3):
    x=np.asarray(x_m,float); v=np.asarray(potential_ev,float)
    if x.ndim!=1 or len(x)<3 or v.shape!=x.shape or np.any(np.diff(x)<=0):
        raise ValueError("x and potential must match an increasing grid with >=3 nodes")
    if effective_mass_ratio<=0 or states<1 or states>len(x)-2:
        raise ValueError("invalid effective mass or state count")
    dx=np.diff(x)
    if not np.allclose(dx,dx[0],rtol=1e-5,atol=0):
        raise ValueError("this finite-difference implementation requires a uniform grid")
    h=dx[0]; coeff=HBAR**2/(2*effective_mass_ratio*M0*h*h*Q)
    n=len(x)-2
    a=np.diag(2*coeff+v[1:-1])+np.diag(np.full(n-1,-coeff),1)+np.diag(np.full(n-1,-coeff),-1)
    vals,vecs=np.linalg.eigh(a)
    order=np.argsort(vals)[:states]; vals=vals[order]; vecs=vecs[:,order]
    full=np.zeros((len(x),len(order))); full[1:-1]=vecs/np.sqrt(h)
    return vals,full
