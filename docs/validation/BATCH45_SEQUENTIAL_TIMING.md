# Batch 45 — Sequential timing characterization

## Scope
This batch adds repeatable exploratory measurement decks for the Batch 44 DFFR wrapper. It defines clock-to-Q, setup, hold, reset recovery and reset removal measurement procedures. It does not publish timing numbers or timing limits.

## Decks
- `cfet_dffr_clock_to_q.cir`: captures CLK, D, reset, Q and QB.
- `cfet_dffr_setup_sweep.cir`: set `TSETUP` for each sweep point.
- `cfet_dffr_hold_sweep.cir`: set `THOLD` for each sweep point.
- `cfet_dffr_recovery_removal.cir`: set `TREL` around the active clock edge.

All timing definitions use 50% VDD crossings. Setup = clock crossing minus data crossing. Hold = data crossing minus clock crossing. Recovery = clock crossing minus reset deassertion. Removal = reset deassertion minus clock crossing. Record negative results as observed failures/violations; do not silently clamp them.

## Run
From repository root:
```bash
mkdir -p results/batch45
python -m unittest tests/unit/test_batch45_timing_assets.py -v
ngspice -b tests/spice/cfet_dffr_clock_to_q.cir
ngspice -b tests/spice/cfet_dffr_setup_sweep.cir
ngspice -b tests/spice/cfet_dffr_hold_sweep.cir
ngspice -b tests/spice/cfet_dffr_recovery_removal.cir
```

Analyze a trace after confirming its header and signal names:
```bash
python tools/characterization/analyze_sequential_timing.py results/batch45/clock_to_q.dat --kind clock-to-q-rise
```
For other metrics, use `--kind clock-to-q-fall|setup|hold|recovery|removal`. For setup/hold/recovery/removal, edit the corresponding parameter in the deck and rerun each sweep point. Preserve every trace with its parameter value.

## Required engineering record
Record simulator version, repository commit, model/deck hash, VDD, temperature, load, input slew, parameter value, waveform, extracted 50% crossing time and whether the output captured the intended state. Repeat across multiple load and slew values only after the nominal test is understood.

## Acceptance gates
- [ ] Python asset tests pass.
- [ ] Each ngspice deck parses and completes.
- [ ] Trace headers and analyzer signal names agree.
- [ ] Clock-to-Q rise/fall are measured on valid transitions.
- [ ] Setup/hold sweep establishes a capture boundary, not just a single delay.
- [ ] Recovery/removal sweep checks reset release around clock edge.
- [ ] Metastability and ambiguous outcomes are flagged, not reported as valid timing.

## Limitations
The Batch 44 circuit is a proposed latch/flip-flop topology built from a reduced-order behavioral CFET surrogate. These decks are measurement infrastructure, not evidence of a working sequential cell. The surrogate has no validated internal charge-storage, noise, metastability or calibrated transient behavior. Timing values must not be used to create production Liberty constraints or claim process capability. No TCAD correlation, silicon data, PVT characterization, layout, DRC/LVS or foundry qualification is included.
