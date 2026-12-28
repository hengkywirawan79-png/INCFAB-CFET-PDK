# Batch 50 — CFET Research Parasitic Extraction

## Delivered
- Rectangle-based lumped wire resistance estimate.
- Ground capacitance estimate from area and edge-length coefficients.
- Pairwise parallel-edge coupling estimate for same-layer shapes.
- Explicit contact/via series-resistance inputs.
- JSON report and basic SPEF text export.
- Unit-test fixtures and CLI.

## Run
```bash
python -m unittest tests/unit/test_batch50_parasitics.py -v
python tools/parasitics/extract_rc.py tests/fixtures/batch50_rc_layout.json \
  pdk/parasitics/research_rc_technology.json \
  --json results/batch50/rc.json --spef results/batch50/rc.spef
```

## Model limitations
This is a software prototype, not a 2D/3D electrostatic or electromagnetic field solver. It uses idealized rectangles, lumped estimates, and user-supplied contact/via resistance. It does not derive resistance from process corners, temperature, width-dependent scattering, liner/barrier effects, current crowding, CMP, or real material stacks. Capacitance estimates omit a rigorous dielectric stack solution, fringing-field solution, substrate coupling, and detailed 3D CFET geometry.

The SPEF writer is an initial interchange-format prototype and has not been checked with an independent SPEF parser or STA tool. No parasitic values are calibrated to silicon or a foundry PDK. No extracted result should be used for signoff, tapeout, or performance claims.
