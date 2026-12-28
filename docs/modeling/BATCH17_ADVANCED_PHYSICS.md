# Batch 17 — Advanced semiconductor physics

This batch adds reusable phenomenological and first-order physics helpers:
- normalized Fermi-Dirac half-order integrals by finite-range numerical quadrature;
- empirical logarithmic bandgap narrowing;
- a single-level incomplete-ionization occupancy approximation;
- Caughey-Thomas doping mobility and Matthiessen combination;
- smooth high-field velocity saturation;
- parameterized surface-roughness and phonon-limited mobility;
- interface-trap occupancy and sheet charge;
- infinite-well first-subband confinement energy;
- Varshni silicon bandgap and approximate intrinsic concentration temperature scaling.

These models are deliberately parameterized and must be calibrated to material, orientation, strain, process and temperature data. The Fermi-Dirac quadrature is a numerical approximation; its integration range and resolution need convergence checks. The incomplete-ionization expression is a simplified level model and does not cover compensation or multiple dopant species.
