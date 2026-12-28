# Batch 55 — CFET Compact-Model Research Framework

## Deliverables
- Eight-terminal Verilog-A candidate for independent N/P channels.
- Python reference evaluator with smooth charge/current expressions.
- Explicit N/P terminal-current reference directions.
- Gate charge bookkeeping with inter-tier gate coupling.
- Parameter dictionary and extraction dataset schema.
- Bias-point evaluator and unit tests.

## Python evaluation
```bash
python tools/models/evaluate_compact_model.py \
  pdk/models/compact_model_parameters.json \
  tests/fixtures/batch55_bias_points.csv \
  --output build/models/batch55_model_output.csv
python -m unittest tests/unit/test_batch55_compact_model.py -v
```

## Model formulation
The channel candidate uses a smoothed difference of squared softplus terms
for source-side and drain-side overdrive. N and P branches are independently
controlled. Gate charge terms include a symmetric inter-tier coupling capacitor.

## Critical limitations
This is a compact-model research candidate, not a validated CFET compact model.
It does not yet include implemented series-resistance voltage drops, body
effect, self-heating, noise, non-quasi-static effects, quantum confinement,
tunneling, process variability, or a complete terminal charge-conservation
matrix. The exposed resistance parameters are reserved for later development.

The Verilog-A file has not been compiled in a simulator. The Python evaluator
and unit tests have not been executed in this batch. The fixture contains only
a header and one zero-bias placeholder row; it is not measurement data.

## Required calibration data
Collect independently identified TCAD or laboratory data with device geometry,
process revision, bias conditions, temperature, solver/instrument configuration,
and uncertainty. Fit N/P current parameters separately, then validate against
held-out bias points. Fit terminal capacitances and coupling independently.
Never report placeholder values as measured, TCAD-extracted, or foundry data.
