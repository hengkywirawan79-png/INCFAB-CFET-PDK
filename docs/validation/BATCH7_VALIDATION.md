# Batch 7 validation plan

## Required software tests
Run pytest from repository root. Compare numerical derivatives against
independent finite-difference calculations. Check charge sum per device over
a bias grid. Check current symmetry under drain-voltage reversal and continuity
through threshold. Test series-resistance iteration for convergence and report
non-convergent bias points.

## Simulator correlation
Implement the same current and charge equations in Verilog-A. Compare Python
and simulator DC sweeps, then AC small-signal parameters and transient terminal
currents. Use identical units, sign conventions, and parameter values.

## Physics calibration
Fit the smooth current parameters to calibrated device data or TCAD over a
declared geometry and bias domain. Replace symmetric charge partition with a
validated charge model. Extract overlap capacitances and contact resistances.
No tests or model correlations are claimed until actually run and recorded.
