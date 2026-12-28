# Batch 18 — Quantum and electrothermal CFET building blocks

## Quantum
The 1-D effective-mass solver discretizes the stationary envelope-function equation with hard-wall endpoints:
[-hbar^2/(2m*) d2/dx2 + V(x)] psi = E psi.
Potential and energy are eV; x is metres; m* is relative to free-electron mass. The Schrödinger-Poisson driver is a fixed-point interface whose caller must provide a charge-consistent potential update. The subband population helper uses a non-degenerate 2-D Boltzmann approximation.

## N/P coupling
Band alignment is affinity-based bookkeeping. Inter-tier electrostatics uses a two-node lumped capacitance network, not a 3-D Poisson solution.

## Thermal
The two-tier thermal network solves a steady-state two-node resistance model. The electrothermal driver wraps a user-supplied electrical/thermal evaluator. Temperature-dependent mobility and threshold shift are parameterized approximations.

## Limitations
No valley degeneracy/orientation-specific masses, nonparabolic bands, exchange-correlation, tunneling, self-consistent carrier charge integration, transient heat flow, anisotropic thermal conductivity, or calibrated CFET material stack are included.
