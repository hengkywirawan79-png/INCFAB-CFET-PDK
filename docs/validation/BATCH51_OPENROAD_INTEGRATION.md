# Batch 51 — OpenROAD Integration Scaffold

## Delivered
- OpenROAD-flow-scripts-style platform configuration adapter.
- Minimal inverter RTL and SDC example.
- Generator wrapper for the existing research LEF and Liberty metadata.
- Platform audit JSON identifying missing prerequisites.
- Launcher that intentionally stops before place-and-route while technology data
  is incomplete.

## Generate artifacts
```bash
python tools/openroad/prepare_platform.py
python -m unittest tests/unit/test_batch51_openroad_assets.py -v
```

Generated outputs are written to `build/openroad/incfab/`.

## Why place-and-route is not launched
The repository does not yet contain a valid process technology LEF, validated
routing/via stack, OpenROAD-compatible RC extraction technology, antenna and
PDN rules, or characterized timing/power tables. Existing LEF/Liberty values
are illustrative research metadata. Launching place-and-route against these
incomplete inputs would create misleading results.

The adapter is therefore an integration scaffold, not a working signoff
platform. OpenROAD, OpenSTA, synthesis, placement, routing, extraction, DRC,
LVS, and GDS export have not been executed in this batch.
