# Batch 15 — Electrical solver foundation

All routines are Python research kernels using SI units unless a function explicitly documents otherwise. Run tests from repository root with a configured Python environment containing NumPy and pytest.

The Poisson solver uses a nonuniform-grid finite-difference stencil with fixed Dirichlet endpoint potentials. Carrier densities use non-degenerate Boltzmann statistics and are returned in cm^-3. Transport helpers expect SI densities (m^-3), mobility (m^2/Vs), diffusion (m^2/s), field (V/m), and coordinates (m). Do not mix the carrier-statistics output directly into SI transport without multiplying by 1e6.

The Newton routine is a generic nonlinear algebra solver; it is not yet coupled to the semiconductor equations. The bias sweep expects a user-supplied evaluator.

See [Batch 15 validation](../../docs/validation/BATCH15_VALIDATION.md) for scope and verification limits.
