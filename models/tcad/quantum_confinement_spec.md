# Nanosheet quantum confinement model specification

## Model hierarchy
1. Classical drift-diffusion baseline for numerical debugging.
2. Density-gradient or effective-potential correction for exploratory sweeps.
3. Schrödinger-Poisson subband treatment for higher-fidelity channel analysis.

For a simple infinite-well sanity estimate, the lowest confinement energy is
E1 = (hbar^2 pi^2)/(2 m* Lc^2), where Lc is the confined dimension and m*
is the corresponding transport/confinement effective mass. This is a scale
estimate only: real nanosheets have finite barriers, anisotropic valleys,
non-parabolic bands and electrostatic coupling.

## Required inputs
Crystal orientation, transport direction, material composition, effective
mass tensor, dielectric environment, physical sheet width/thickness,
interface potential and carrier statistics.

## Validation
Compare quantum-corrected charge and threshold shifts against a
Schrödinger-Poisson reference over multiple sheet thicknesses and biases.
Demonstrate mesh and subband convergence. Do not apply a universal constant
threshold correction across geometry or bias.
