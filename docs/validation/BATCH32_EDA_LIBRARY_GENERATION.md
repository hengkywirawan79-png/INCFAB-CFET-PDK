# Batch 32 — EDA-neutral device library generation

## Delivered
- SVG symbol generator driven by the logical terminal map.
- CFET inverter SPICE netlist generator.
- Illustrative corner parameter application helper.
- EDA-neutral library manifest.
- Symbol metadata with explicit terminal ordering and optional thermal pin.
- Library reference/terminal consistency checker.
- Unit tests authored for generator and manifest behavior.

## Scope and limitations
SVG is a generic visual pin diagram, not a native symbol for a specific EDA system. The inverter generator emits a research SPICE template; it does not prove inverter operation or model correctness. Its selected corner is recorded in generated comments, while the current SPICE subcircuit does not consume corner multipliers automatically. The corner loader modifies only recognized Python parameter keys and inherits the placeholder status of the corner table.

No native Cadence, Siemens, Synopsys, KiCad, xschem, KLayout or OpenROAD library importer is included. No DRC/LVS, simulation, extraction, or physical verification is claimed. A selected target EDA stack is required before native library generation can be implemented.
