# Batch 5 validation plan

## Software checks
- Reject non-positive geometry and invalid material parameters.
- Confirm interlayer capacitance decreases as gap increases.
- Confirm capacitance increases with overlap area and dielectric constant.
- Confirm zero gate overdrive produces zero baseline channel current.
- Confirm positive power produces non-negative temperature rise.
- Confirm mobility temperature scaling reduces current as temperature rises.
- Confirm coupling coefficients outside [0, 1] are rejected.

## Physics validation still required
1. Compare electrostatic coupling against 2-D/3-D TCAD.
2. Compare capacitance against field-solver extraction.
3. Compare thermal response against electrothermal TCAD and test structures.
4. Compare contact/access resistance against Kelvin structures.
5. Calibrate nFET and pFET independently before stack-level fitting.

No validation result is implied by this plan. Tests must be executed and model
parameters calibrated before the implementation can be considered predictive.
