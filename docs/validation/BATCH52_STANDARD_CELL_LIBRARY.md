# Batch 52 — INCFAB Standard-Cell Library Catalog

## Scope
This batch establishes a broad functional catalog and generates behavioral
Verilog reference modules. It covers inverter/buffer, NAND/NOR/AND/OR, XOR/XNOR,
MUX, AOI/OAI, half-adder/full-adder, latch, DFF, asynchronous reset/set and
combined reset/set cell families.

The catalog currently contains 28 X1 logical cell definitions.
X2 and X4 are recorded as planned drive-strength variants only. They do not
have validated transistor dimensions, physical abstracts, timing, power, or
area scaling.

## Generate
```bash
python tools/standard_cells/build_catalog.py \
  pdk/standard_cells/incfab_cell_catalog.json \
  --verilog build/standard_cells/incfab_cells.v \
  --audit build/standard_cells/catalog_audit.json
python -m unittest tests/unit/test_batch52_standard_cell_catalog.py -v
```

## Qualification boundary
The generated Verilog is functional reference RTL, not transistor-level
simulation. This batch does not establish manufacturable cell layouts,
complete LEF macros, characterized Liberty arcs, setup/hold constraints,
clock-to-Q, power, signal integrity, DRC/LVS, or silicon correlation.
Existing Batch 46–48 LEF/Liberty/layout assets remain illustrative and are
not automatically promoted to qualified cells by this catalog.
