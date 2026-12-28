# Batch 54 — CFET Device Sizing and Optimization

## Delivered
- Parameterized N/P surrogate coefficients and candidate scale factors.
- Series/parallel effective-beta approximation for inverter, NAND2–4 and NOR2–4.
- Inverter switching-point proxy.
- Input-capacitance bookkeeping proxy.
- Normalized load-over-beta ranking metric.
- JSON and CSV sweep report generator.
- SPICE parameter-sweep starter deck and unit tests.

## Run the analytical sweep
```bash
python tools/characterization/analyze_cell_sizing.py \
  pdk/characterization/device_sizing_study.json \
  --json build/characterization/batch54_sizing.json \
  --csv build/characterization/batch54_sizing.csv
python -m unittest tests/unit/test_batch54_device_sizing.py -v
```

## Interpretation
The sweep ranks combinations of surrogate coefficients. It does not infer
physical gate length, nanosheet width, stack height, contact resistance,
electrostatics, mobility, current density, thermal behavior, or manufacturable
dimensions. The series/parallel reduction and capacitance scaling are explicit
first-order bookkeeping assumptions. The load-over-beta score is not delay.

The inverter switching-point expression is a square-law-style proxy and is
not reliable for CFET short-channel or strongly coupled behavior without
calibration.

## Required next validation
1. Replace placeholder coefficients with TCAD-extracted or measured device data.
2. Calibrate terminal currents and capacitances across bias and temperature.
3. Compare the reduced-order model against TCAD at multiple operating points.
4. Run SPICE sweeps with a supported simulator and retain raw logs/waveforms.
5. Extract actual layout parasitics before timing/power characterization.
6. Generate Liberty tables only from validated simulation/measurement data.

No SPICE execution, TCAD calibration, physical sizing, PVT qualification, or
silicon correlation is claimed by this batch.
