"""Residual-vector assembly contract for 1-D Poisson/electron/hole equations."""
import numpy as np

def assemble_coupled_residual(poisson_residual, electron_residual, hole_residual):
    arrays=[np.asarray(v,dtype=float).ravel() for v in
            (poisson_residual,electron_residual,hole_residual)]
    if not arrays[0].size or any(a.shape!=arrays[0].shape for a in arrays):
        raise ValueError("all three residual blocks must be non-empty and equal length")
    return np.concatenate(arrays)

def split_coupled_state(state, node_count):
    u=np.asarray(state,float)
    if node_count<1 or u.size!=3*node_count: raise ValueError("state must contain 3N unknowns")
    return u[:node_count],u[node_count:2*node_count],u[2*node_count:]
