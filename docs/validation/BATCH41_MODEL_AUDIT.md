# Batch 41.01 — Existing model audit

## Inspected assets
- models/analytical/incfab_cfet_reference.py: long-channel square-law n/p reference equations.
- models/spice/incfab_cfet_subckt.spice: reduced-order behavioral N/P subcircuit.
- pdk/standard_cells/architectures/INV_X1.json: conceptual complementary inverter topology.
- docs/validation/BATCH30_SPICE_INTEGRATION.md: records that simulator execution and Python/SPICE correlation were not performed.

## Findings
1. The Python model is a basic analytical reference, not a calibrated compact model.
2. The SPICE subcircuit is a behavioral surrogate, not a physics-complete vertically coupled CFET model.
3. The inverter architecture declares logical connectivity but has not previously been simulated or physically laid out.
4. Existing subcircuit pin order: DN SN GN BN DP SP GP BP.
5. This batch connects N/P drain terminals to one output, both gate terminals to one input, and body terminals to their respective supply references.

## Interpretation gate
A successful run demonstrates only that this behavioral testbench executes and produces a qualitative logic response. It does not validate CFET electrostatics, physical stacking, process integration, silicon behavior, or foundry compatibility.
