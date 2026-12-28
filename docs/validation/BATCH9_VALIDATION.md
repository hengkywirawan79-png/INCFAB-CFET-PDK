# Batch 9 verification workflow

## Python regression
Run from repository root:
`python tests/benchmarks/run_model_regression.py`
and
`pytest -q tests/unit`.
Record Python, pytest, OS, commit SHA, command, exit code, and logs.

## Model checks
- DC current polarity and continuity.
- Charge sum per device.
- Capacitance row/column residuals.
- Finite-difference step convergence.
- Series-resistance solver convergence.
- Temperature monotonicity and leakage parameter bounds.

## SPICE correlation
Compile Verilog-A in a selected simulator, then run DC, AC, and transient decks.
Compare against Python using identical parameters and sign conventions. Store
raw outputs and numerical error metrics.

## Physical validation
Software tests do not validate device physics. Calibrate against process-specific
TCAD and measured structures before predictive claims.
