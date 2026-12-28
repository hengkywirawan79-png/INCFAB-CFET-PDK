# Batch 53 — Transistor-Level Cell Architecture

## Delivered
- Topology metadata for 28 standard-cell functions.
- Explicit paired N/P CFET topology for inverter, NAND2–4 and NOR2–4.
- Hierarchical SPICE subcircuit generation for buffers, AND/OR, XOR/XNOR,
  MUX2, half-adder and full-adder.
- Sizing coefficient placeholders for X1/X2/X4.
- Unit tests for series/parallel stack connectivity and generated subcircuits.

## Generate
```bash
python tools/standard_cells/build_transistor_library.py \
  pdk/standard_cells/transistor_architectures.json \
  --spice build/standard_cells/incfab_transistor_cells.spice \
  --audit build/standard_cells/batch53_audit.json
python -m unittest tests/unit/test_batch53_transistor_library.py -v
```

## Critical model boundary
The underlying `INCFAB_CFET_RESEARCH` subcircuit is a reduced-order behavioral
surrogate containing paired N/P current branches. It is not a calibrated
compact model or a physically validated CFET transistor. BETAN/BETAP values
are model coefficients, not extracted device widths or measured drive strengths.

Sequential DFF/DFFR/DLATCH cells continue to reference the earlier behavioral
wrappers. DFFS and DFFRS require a dedicated, verified set/reset topology before
a transistor-level SPICE implementation is claimed. Complex combinational
cells are hierarchical compositions, not individually optimized layouts.

No SPICE simulation, transistor sizing optimization, DRC/LVS, physical layout,
Liberty characterization, TCAD correlation, or silicon validation is claimed.
