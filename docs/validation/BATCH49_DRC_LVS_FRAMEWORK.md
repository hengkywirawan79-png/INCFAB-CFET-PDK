# Batch 49 — Research DRC and LVS Framework

## Delivered
- JSON rectangle checks for positive geometry, per-layer minimum width and
  same-layer spacing between different declared nets.
- Declared-net terminal-list comparison for layout and schematic JSON.
- Illustrative rule deck and matching/mismatching fixtures.
- Machine-readable reports with explicit non-signoff status.

## Run
```bash
python -m unittest tests/unit/test_batch49_verification.py -v
python tools/verification/run_drc.py tests/fixtures/batch49_layout.json \
  pdk/verification/research_drc_rules.json -o results/batch49/drc.json
python tools/verification/run_lvs.py tests/fixtures/batch49_layout.json \
  tests/fixtures/batch49_schematic.json -o results/batch49/lvs.json
```

## Limitations
This DRC checks only rectangular fixture geometry and the explicitly listed
minimum-width/spacing rules. It does not check enclosure, extension, density,
antenna, coloring, cut rules, well/tap rules, CFET vertical alignment, or
process-specific constraints.

This LVS compares declared net terminal lists. It does not extract connectivity
from polygons, contacts or vias and is not a geometric layout-versus-schematic
engine. The fixture is not the Batch 48 generated layout, whose shapes do not
yet carry verified net connectivity.

Rule values are placeholders, not foundry design rules. No commercial or
open-source signoff engine has been run. No DRC-clean, LVS-clean, manufacturable,
or foundry-qualified claim is made.

## Next
Implement polygon/contact/via-aware extraction, device recognition, hierarchy,
full rule-deck semantics, and cross-check against KLayout/Netgen or another
independent verification tool using a declared research process stack.
