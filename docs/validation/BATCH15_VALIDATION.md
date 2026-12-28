# Batch 15 validation status

## Delivered
- 1-D finite-difference Poisson boundary-value kernel.
- Boltzmann carrier statistics helper.
- Einstein relation and first-order drift-diffusion particle flux helper.
- Damped Newton nonlinear system solver.
- Dirichlet boundary-condition utility.
- Generic DC bias sweep wrapper.
- 1-D continuity and integrated charge diagnostics.
- Unit-test source for core numerical paths.

## Explicit limitations
This is a numerical kernel foundation, not a complete semiconductor TCAD solver. It does not yet solve a coupled nonlinear Poisson/electron-continuity/hole-continuity system. Transport flux is a centered first-order approximation and may oscillate at high fields; no Scharfetter-Gummel discretization is included. Carrier statistics are Boltzmann only. No Fermi-Dirac integrals, impact ionization, tunneling, quantum transport, transient integration, 2-D/3-D mesh, or calibrated material models are included.

## Verification status
Tests are authored but have not been executed in this repository environment. No numerical convergence study, mesh refinement study, commercial TCAD comparison, or silicon correlation is claimed.
