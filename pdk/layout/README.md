# INCFAB CFET research layout

Generate template geometry:
```bash
python tools/layout/generate_cell_layout.py pdk/layout/cell_layout_templates.json \
  --output build/layout/INCFAB_CFET_RESEARCH_LAYOUT.json
```

Optional KLayout GDS export:
```bash
klayout -b -r tools/layout/export_gds_klayout.py
```

All current dimensions, layers and shapes are illustrative placeholders. Generated
GDS is a visualization/export test artifact, not a mask-ready design.
