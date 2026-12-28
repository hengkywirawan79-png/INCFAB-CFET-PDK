# Batch 6 validation requirements

The Batch 6 files provide reduced-order model components and a preliminary
Verilog-A interface. The tests are authored, not yet executed.

## Software regression
Run the Python unit suite with pytest from the repository root after ensuring
the repository is importable as a package. Validate Verilog-A syntax with the
target simulator; dialect compatibility is simulator-dependent.

## Physics validation
- Fit electrostatic screening coefficients to 2-D/3-D TCAD sweeps.
- Solve quantum confinement with Schrödinger-Poisson or calibrated quantum
  correction data; do not treat the placeholder inverse-thickness term as
  universal physics.
- Extract inter-device capacitances with a 3-D field solver.
- Extract contact/via resistance from dedicated Kelvin structures.
- Calibrate the multi-node thermal impedance matrix against electrothermal TCAD
  and measured thermal test structures.
- Measure covariance for paired n/p threshold and geometry variations.

## Release gate
No Batch 6 component is signoff-ready. The Verilog-A file is a behavioral stub,
not a validated compact model. Do not use for tapeout, yield prediction, or
foundry process claims.
