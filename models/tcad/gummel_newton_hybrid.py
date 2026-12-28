"""Gummel warm-start followed by sparse Newton correction."""
import numpy as np
from models.tcad.gummel_3d import solve_gummel_3d
from models.tcad.newton_sparse_3d import solve_sparse_newton
from models.tcad.coupled_residual_3d import pack_state_3d
def solve_gummel_newton_3d(initial,solve_poisson,solve_electrons,solve_holes,
                           residual,jacobian=None,sparsity_pattern=None,
                           gummel_iterations=20,newton_iterations=30,tolerance=1e-7,
                           positive_density_blocks=True):
    warm,gi=solve_gummel_3d(initial,solve_poisson,solve_electrons,solve_holes,
                            tolerance=tolerance,max_iterations=gummel_iterations,damping=0.5)
    shape=warm["potential_v"].shape
    x=pack_state_3d(warm["potential_v"],warm["electron_m3"],warm["hole_m3"])
    n=int(np.prod(shape)); positive=tuple(range(n,3*n)) if positive_density_blocks else ()
    solution,ni=solve_sparse_newton(residual,x,jacobian=jacobian,
        sparsity_pattern=sparsity_pattern,positive_indices=positive,
        tolerance=tolerance,max_iterations=newton_iterations)
    return solution,{"gummel":gi,"newton":ni,"grid_shape":shape}
