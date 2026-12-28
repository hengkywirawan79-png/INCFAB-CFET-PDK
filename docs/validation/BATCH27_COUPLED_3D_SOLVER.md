# Batch 27 — coupled 3-D semiconductor solver foundation

## Deliverables
- poisson_3d_sparse.py: sparse CSR Poisson assembly and solve (SciPy).
- continuity_3d.py: Cartesian edge-flux divergence and steady continuity residual.
- recombination.py: SRH, radiative and Auger rate models.
- coupled_residual_3d.py: charge density, state packing and scaled residual assembly.
- jacobian_3d.py: central finite-difference Jacobian and optional CSR conversion.
- gummel_3d.py: damped Poisson/electron/hole subsolver orchestration.
- cfet_coupled_operating_point.py: N/P tier callback coupling through lumped capacitance.
- conservation_3d.py: global flux balance diagnostics.
- tests/unit/test_batch27_coupled_solver.py: unit tests authored.

## Critical numerical scope
The sparse Poisson matrix still assumes uniform Cartesian spacing and a node-centered 7-point stencil. It uses arithmetic face permittivity averaging and Dirichlet boundary faces. SciPy is required for this sparse module. The continuity routine uses a uniform-grid node-centered divergence approximation; boundary control volumes are not separately weighted. Recombination coefficients and lifetimes must be supplied from calibrated material data.

The finite-difference Jacobian is dense and scales poorly. Gummel iteration is an orchestration engine using caller-supplied subsolvers; it is not a self-contained nonlinear device solver. N/P operating-point coupling is a lumped capacitance callback iteration, not a single shared-mesh CFET solve.

Tests are authored but have not been executed. No numerical convergence, TCAD calibration, silicon correlation, process qualification or foundry sign-off is claimed.
