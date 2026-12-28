# Batch 39 — Unified CFET PDK integration

## Integrated artifacts

- Unified research PDK profile linking technology, devices, process, layout, corners, characterization and reliability.
- Device model registry for N nanosheet, P nanosheet and complementary stacked CFET definitions.
- Unified profile validator for required files, JSON parsing and registry references.
- Device/process consistency pre-check.
- Integrated regression launcher for selected configuration, process-flow and analytical-model checks.
- Regression matrix describing implemented and still-open verification domains.
- Integration test source.

## Scope

The validators check file presence, JSON syntax and selected references. They do not perform full JSON Schema validation, foundry DRC/LVS, physical mask verification, simulator model compilation, SPICE convergence, TCAD calibration or silicon validation. The regression launcher executes only the scripts explicitly listed in its source; it is not a substitute for a full CI pipeline.

## Release status

This is an integration candidate for a research PDK. Existing parameter values, process corners, layer assignments and process flow remain illustrative unless independently validated. Test source is authored; this commit does not claim tests have been executed. Verilog-A remains uncompiled and no foundry qualification is claimed.

## Exit criteria before release packaging

1. Run and fix all Python tests in a pinned environment.
2. Validate all JSON against formal schemas.
3. Compile Verilog-A in a named simulator and run SPICE regression.
4. Add reproducible geometry/DRC/LVS checks.
5. Correlate electrical models against TCAD and measured silicon.
6. Freeze versioned process assumptions and provenance.
