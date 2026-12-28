"""Dirichlet boundary application for 1-D nodal systems."""
import numpy as np

def apply_dirichlet(matrix, rhs, node_values):
    A=np.asarray(matrix,float).copy(); b=np.asarray(rhs,float).copy()
    if A.ndim!=2 or A.shape[0]!=A.shape[1] or b.shape!=(A.shape[0],):
        raise ValueError("matrix must be square and rhs must match")
    for idx,value in node_values.items():
        if not isinstance(idx,int) or idx<0 or idx>=len(b): raise IndexError("boundary node out of range")
        b-=A[:,idx]*float(value); A[:,idx]=0.0; A[idx,:]=0.0; A[idx,idx]=1.0; b[idx]=float(value)
    return A,b
