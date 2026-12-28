# Batch 46 — Liberty Generator

## Scope
Adds a JSON-to-Liberty generator for research cell metadata. It supports library units,
operating conditions, cell areas, pin directions/functions, sequential `ff` groups,
basic timing arcs, and optional explicitly supplied lookup tables.

## Critical evidence boundary
The example library is a structural skeleton. Placeholder areas and zero input
capacitances are not extracted or measured values. No delay, transition, setup,
hold, recovery, removal, power, or noise tables are fabricated. Timing lookup
tables are emitted only if numeric data are supplied in the input JSON.

The example CFET research library is not a foundry library and is not qualified
for signoff, tapeout, or production implementation.

## Run
```bash
python tools/liberty/generate_liberty.py \
  pdk/liberty/incfab_research_library.json \
  --output build/liberty/INCFAB_CFET_RESEARCH.lib
python -m unittest tests/unit/test_batch46_liberty_generator.py -v
```

## Remaining work
- Validate generated syntax with an installed Liberty parser / synthesis tool.
- Replace placeholders with measured characterization.
- Add complete timing sense/arcs for every input-output pair.
- Add setup/hold and recovery/removal constraints for sequential cells.
- Add power, leakage, max transition/capacitance and operating corners.
- Correlate tables against validated SPICE/TCAD models and silicon.
