# Batch 26 — 3-D device-physics integration

## New modules
- grid_3d.py: uniform Cartesian grid validation.
- poisson_3d.py: dense 7-point finite-difference Poisson solve with Dirichlet faces.
- carrier_statistics_3d.py: Boltzmann electron/hole densities.
- scharfetter_gummel_3d.py: Cartesian edge fluxes using the existing Bernoulli function.
- cfet_intertier_coupling_3d.py: parallel-plate N/P tier coupling and dielectric displacement.
- quantum_trap_charge_3d.py: density-gradient-inspired correction proxy and interface trap volume charge.
- electrothermal_3d.py: Joule heating source and local lumped thermal update.
- cfet_dc_operating_point_3d.py: generic damped outer iteration contract.
- tests/unit/test_batch26_physics_3d.py: small-grid tests authored.

## Numerical scope
The Poisson routine uses a dense matrix and is suitable only for tiny verification grids; production needs sparse assembly and robust nonlinear solvers. It assumes uniform Cartesian spacing and scalar/grid relative permittivity. Carrier statistics are non-degenerate Boltzmann. Transport returns edge fluxes but does not yet assemble coupled electron/hole continuity equations or recombination. N/P coupling is a lumped parallel-plate approximation, not a fully resolved dielectric interface. Quantum correction is a heuristic density proxy, not a Schrödinger-Poisson solution. Thermal update is local and omits spatial heat conduction.

## Critical validation notes
The DC driver is an orchestration interface: the caller must supply a physically consistent residual and correction. It does not itself construct or solve a coupled semiconductor Jacobian. Unit tests are authored but not executed in this commit. No TCAD calibration, silicon correlation, process qualification, or foundry sign-off is claimed.
