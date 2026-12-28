# TCAD equation set specification

## Electrostatics
Solve Poisson's equation in semiconductor and dielectric domains:

abla · (epsilon · 
abla phi) = -rho.
For semiconductor regions, rho includes ionized dopants and mobile carrier
charge. Dielectric interfaces require continuity of potential and the
appropriate normal displacement condition, except where fixed interface
charge is explicitly modeled.

## Carrier transport
The baseline drift-diffusion formulation uses:
J_n = q mu_n n E + q D_n grad(n)
J_p = q mu_p p E - q D_p grad(p)
with E = -grad(phi), and continuity equations:
d n/dt = (1/q) div(J_n) + G_n - R_n
d p/dt = -(1/q) div(J_p) + G_p - R_p.

Sign conventions must be adapted consistently to the simulator. Include
Einstein relation only when its assumptions are appropriate.

## Required extensions for nanosheet CFET
- Fermi-Dirac statistics where degenerate doping requires them.
- Quantum confinement correction or Schrödinger-Poisson treatment.
- High-field mobility and velocity saturation.
- Band-gap narrowing and recombination models where justified.
- Interface traps, fixed charge and work-function boundary conditions.
- Self-heating and thermal boundary resistance for electrothermal studies.

This is a solver-neutral equation specification, not a calibrated model deck.
