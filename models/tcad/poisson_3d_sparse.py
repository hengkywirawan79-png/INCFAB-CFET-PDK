"""Sparse 7-point Poisson assembly/solve on a uniform Cartesian grid (SI)."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from models.tcad.grid_3d import validate_uniform
EPS0=8.8541878128e-12
def assemble_poisson_3d_sparse(grid,rho_c_m3,epsilon_r,boundary_v):
    dx,dy,dz=validate_uniform(grid); shape=grid["shape"]; rho=np.asarray(rho_c_m3,float)
    if rho.shape!=shape: raise ValueError("rho shape must match grid")
    eps=np.asarray(epsilon_r,float)
    if eps.ndim==0: eps=np.full(shape,float(eps))
    if eps.shape!=shape or np.any(eps<=0): raise ValueError("epsilon_r must be positive scalar or grid array")
    phi=np.zeros(shape); fixed=np.zeros(shape,bool)
    for key,value in boundary_v.items():
        axis,side=key.split("_")
        if axis not in ("x","y","z") or side not in ("min","max"): raise ValueError("boundary key must be axis_min or axis_max")
        sl=[slice(None)]*3; sl[("x","y","z").index(axis)]=0 if side=="min" else -1
        phi[tuple(sl)]=float(value); fixed[tuple(sl)]=True
    unknown=np.argwhere(~fixed); lookup={tuple(p):i for i,p in enumerate(unknown)}
    rows=[]; cols=[]; data=[]; rhs=np.zeros(len(unknown)); coeff=(1/dx**2,1/dy**2,1/dz**2)
    for row,pos in enumerate(unknown):
        i,j,k=map(int,pos); diag=0.0
        for axis,c in enumerate(coeff):
            for step in (-1,1):
                q=[i,j,k]; q[axis]+=step; q=tuple(q)
                face_eps=0.5*(eps[i,j,k]+eps[q]); a=c*face_eps/eps[i,j,k]
                diag-=a
                if fixed[q]: rhs[row]-=a*phi[q]
                else: rows.append(row); cols.append(lookup[q]); data.append(a)
        rows.append(row); cols.append(row); data.append(diag)
        rhs[row]+=-rho[i,j,k]/(EPS0*eps[i,j,k])
    matrix=coo_matrix((data,(rows,cols)),shape=(len(unknown),len(unknown))).tocsr()
    return matrix,rhs,{"fixed_mask":fixed,"boundary_potential":phi,"unknown_indices":unknown,"grid_shape":shape}
def solve_poisson_3d_sparse(grid,rho_c_m3,epsilon_r,boundary_v):
    A,b,meta=assemble_poisson_3d_sparse(grid,rho_c_m3,epsilon_r,boundary_v)
    phi=meta["boundary_potential"].copy()
    if len(b): phi[~meta["fixed_mask"]]=spsolve(A,b)
    return phi
