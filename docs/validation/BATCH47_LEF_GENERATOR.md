# Batch 47 — LEF Physical Abstract Generator

## Delivered
- JSON-driven LEF 5.8 text generator.
- Database units, routing/cut layers, a via, placement site, macro dimensions.
- Signal, power and ground pins with rectangular port geometry.
- Per-macro routing obstruction geometry.
- Example INV_X1 and NAND2_X1 abstracts.

## Evidence and limitations
All dimensions, layer pitches, widths, pin rectangles, via shapes and obstructions
are illustrative research placeholders. They are not derived from a real CFET
process design kit, foundry stack, design rules, or completed cell layouts.
No claim of legal routing, manufacturability, DRC/LVS cleanliness, or foundry
compatibility is made.

The generator does not yet model antenna rules, NDRs, density, cut classes,
multi-patterning, detailed pin access, routing constraints, or full LEF/DEF
technology semantics. Validate output with a LEF parser and target place-and-route
tool before integration.

## Run
```bash
python tools/lef/generate_lef.py pdk/lef/incfab_physical_abstracts.json \
  --output build/lef/INCFAB_CFET_RESEARCH.lef
python -m unittest tests/unit/test_batch47_lef_generator.py -v
```

## Next
Replace placeholders with a declared research process stack and actual cell
layout geometry; add parser validation, DRC/LVS, pin-access checks and LEF/DEF
round-trip tests.
