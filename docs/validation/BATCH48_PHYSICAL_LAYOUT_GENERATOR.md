# Batch 48 — CFET Standard-Cell Layout Generator

## Delivered
- Parameterized cell geometry template generator for eight cell names.
- Explicit shape/purpose records for N/P active placeholders, gate placeholder,
  M1 power rails and M2 signal pins.
- Signal, VDD and VSS pin metadata.
- Optional KLayout Python macro to convert generated rectangles to a GDSII file.
- Unit tests for cell inventory, pin presence and positive rectangle dimensions.

## Critical limitations
This is a geometry-pipeline prototype, not a transistor-aware CFET place-and-route
engine. The active regions and gate rectangles are placeholders; the generator
does not instantiate a validated CFET device, construct real source/drain contacts,
enforce enclosure/spacing rules, route transistor nets, or derive shapes from TCAD.
No DRC/LVS, pin-access, density, antenna, extraction, or mask-data validation has
been performed. The GDS macro simply writes the supplied rectangles to layers.

The example layer map and dimensions are invented research placeholders and must
not be interpreted as TSMC, Intel, or any foundry process data.

## Generate geometry JSON
```bash
python tools/layout/generate_cell_layout.py \
  pdk/layout/cell_layout_templates.json \
  --output build/layout/INCFAB_CFET_RESEARCH_LAYOUT.json
python -m unittest tests/unit/test_batch48_layout_generator.py -v
```

## Optional GDS export
With KLayout installed and Python macro support enabled:
```bash
klayout -b -r tools/layout/export_gds_klayout.py
```
The macro expects the generated JSON at the documented build path. Inspect the
result in KLayout; successful file writing does not imply legal or manufacturable
layout.

## Next
Define a coherent research process stack, device-specific CFET geometry, contact
and via rules, cell-specific transistor placement, routing, then DRC/LVS and
parasitic extraction. Replace all placeholder geometry before physical claims.
