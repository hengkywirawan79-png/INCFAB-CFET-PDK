"""Generic damped Newton wrapper for a fully assembled coupled residual."""
import numpy as np
from models.tcad.newton_solver import newton_solve

def solve_coupled_newton(residual, initial_state, tolerance=1e-8, max_iter=40,
                         damping=0.5, jacobian=None):
    x,info=newton_solve(residual,np.asarray(initial_state,float),jacobian=jacobian,
                        tolerance=tolerance,max_iter=max_iter,damping=damping)
    info["solver"]="damped_newton"
    return x,info
