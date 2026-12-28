# Batch 31 — PDK infrastructure and configuration layer

## Added
- PDK directory overview and integration contract.
- Logical technology layer map.
- Conceptual CFET process-stack manifest.
- N-tier and P-tier nanosheet device definitions.
- Complementary stacked CFET device definition.
- Schematic-level inverter example.
- Illustrative process-corner map.
- Configuration consistency checker.

## Intent
The batch turns existing model and geometry assets into a navigable, machine-readable PDK configuration. Device JSON files link to existing Python and Verilog-A models; they do not claim those models are calibrated or simulator-qualified.

## Non-negotiable limitations
1. Layer numbers are software placeholders, not mask layer assignments.
2. The process stack is an architecture description, not a manufacturing recipe.
3. Geometry reference values are illustrative and not process capability limits.
4. Corner factors are illustrative and not measured process statistics.
5. The inverter is a schematic connectivity example, not a validated standard cell.
6. No EDA import, DRC, LVS, parasitic extraction, SPICE run, TCAD correlation, silicon measurement or foundry qualification was performed in this batch.

## Next
Build simulator/library adapters, symbol-generation artifacts, model-card selection plumbing and machine-checkable PDK schema validation. Then establish a chosen EDA stack and run reproducible regression tests.
