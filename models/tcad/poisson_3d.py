"""7-point finite-difference 3-D Poisson operator on a uniform Cartesian grid.

Interior equation: Laplacian(phi) = -rho/epsilon. Dirichlet boundary nodes
are held at supplied potentials. Dense assembly is intended only for tiny tests.
"""
import numpy as np
from models.tcad.grid_3d import validate_uniform
EPS0=8.8541878128e-12
def solve_poisson_3d(grid,rho_c_m3,epsilon_r,boundary_v):
    dx,dy,dz=validate_uniform(grid); shape=grid["shape"]
    rho=np.asarray(rho_c_m3,float)
    if rho.shape!=shape or np.any(np.asarray(epsilon_r)<=0): raise ValueError("charge shape or permittivity invalid")
    eps=np.asarray(epsilon_r,float)
    if eps.ndim==0: eps=np.full(shape,float(eps))
    if eps.shape!=shape: raise ValueError("epsilon_r must be scalar or grid-shaped")
    phi=np.zeros(shape,float); fixed=np.zeros(shape,bool)
    for key,value in boundary_v.items():
        axis,side=key.split("_")
        idx={"x":0,"y":1,"z":2}[axis]; sl=[slice(None)]*3; sl[idx]=0 if side=="min" else -1
        phi[tuple(sl)]=float(value); fixed[tuple(sl)]=True
    unknown=np.argwhere(~fixed); lookup={tuple(p):i for i,p in enumerate(unknown)}
    if not len(unknown): return phi
    A=np.zeros((len(unknown),len(unknown))); b=np.zeros(len(unknown))
    coeff=[1/dx**2,1/dy**2,1/dz**2]
    for row,p in enumerate(unknown):
        i,j,k=map(int,p); diag=0.0
        for axis,c in enumerate(coeff):
            for step in (-1,1):
                q=[i,j,k]; q[axis]+=step; q=tuple(q)
                face_eps=0.5*(eps[i,j,k]+eps[q])
                a=c*face_eps/eps[i,j,k]; diag-=a
                if fixed[q]: b[row]-=a*phi[q]
                else: A[row,lookup[q]]+=a
        A[row,row]+=diag
        b[row]+=-rho[i,j,k]/(EPS0*eps[i,j,k])
    phi[~fixed]=np.linalg.solve(A,b)
    return phi
