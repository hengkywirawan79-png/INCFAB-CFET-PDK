# Batch 28 — nonlinear solver and convergence framework

## Files
- sparse_jacobian_3d.py: central-difference sparse Jacobian with optional structural pattern.
- sparse_linear_solver.py: SciPy sparse direct solve and residual check.
- newton_sparse_3d.py: sparse Newton, Armijo backtracking and positivity constraints.
- residual_scaling_3d.py: characteristic scaling for residual and state blocks.
- gummel_newton_hybrid.py: Gummel warm start plus Newton correction.
- np_shared_electrostatics.py: damped N/P tier surface-potential fixed point.
- bias_continuation.py: adaptive bias stepping with rollback on failed point.
- solver_benchmark_3d.py: small deterministic nonlinear benchmark.
- tests/unit/test_batch28_nonlinear_solver.py: unit tests authored.

## Numerical scope and caveats
SciPy is required. Sparse Jacobian storage does not make finite-difference construction inexpensive: absent a supplied sparsity pattern it evaluates two residuals per state variable and can become computationally prohibitive. The sparse direct solve is a baseline backend, not a scalable iterative preconditioned solver. Positivity constraints apply only to explicitly listed state indices. Residual and state scaling constants must be selected from physical characteristic magnitudes.

The hybrid solver assumes the packed state order [potential, electron density, hole density] and matching flattened residual size. Gummel and N/P shared-potential routines depend on user-supplied subsolvers and phenomenological coupling. Bias continuation trusts each callback's convergence flag and does not independently verify device physics.

Tests are authored but not executed. No calibrated CFET solve, TCAD cross-validation, silicon correlation, or foundry qualification is claimed.
