# Batch 13 TCAD geometry and physics utilities

- `cfet_3d_primitives.py`: axis-aligned box primitives for N/P nanosheet tiers.
- `doping_interpolation.py`: uniform, Gaussian and erfc-style analytic profiles.
- `equation_set.md`: Poisson and drift-diffusion equation specification.
- `result_schema.json`: structured simulation-result record.

The primitive generator intentionally does not perform Boolean solid cleanup,
conformal gate construction, meshing or vendor-specific deck generation. The
doping profiles are mathematical templates, not implant/epitaxy recipes.
