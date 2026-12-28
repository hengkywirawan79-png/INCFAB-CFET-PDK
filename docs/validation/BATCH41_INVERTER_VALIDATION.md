# Batch 41 — CFET inverter end-to-end validation

## Objective
Connect the existing reduced-order N/P behavioral subcircuit to a complementary inverter testbench and define reproducible DC and transient evaluation.

## Ten tasks
| Task | Deliverable |
|---|---|
| 41.01 | Existing-model audit |
| 41.02 | Explicit inverter topology JSON |
| 41.03 | Transistor-level SPICE instance |
| 41.04 | Research test conditions JSON |
| 41.05 | DC sweep deck |
| 41.06 | VTC output target |
| 41.07 | Transient switching deck |
| 41.08 | Trace analysis utility |
| 41.09 | Static asset tests |
| 41.10 | Validation report and release gate |

## Topology
Subcircuit pin order: DN SN GN BN DP SP GP BP.
- N-tier drain: OUT; source/body: VSS.
- P-tier drain: OUT; source/body: VDD.
- Both gate terminals: IN.
- Output load: 2 fF illustrative capacitor.

## Run from repository root
1. Create results/batch41.
2. Run ngspice in batch mode on tests/spice/cfet_inverter_dc.cir.
3. Run ngspice in batch mode on tests/spice/cfet_inverter_transient.cir.
4. Run Python unittest discovery for tests/unit/test_batch41_inverter_assets.py.

Normalize simulator transient output to CSV columns time_s,vin_v,vout_v,ivdd_a before using tools/spice/analyze_inverter_trace.py.

## Expected qualitative behavior
- Low input: P branch pulls OUT toward VDD.
- High input: N branch pulls OUT toward VSS.
- DC sweep: inverter-like transfer curve.
- Transient: output switches opposite to input, subject to the surrogate model and load.

These are expected behaviors, not measured outcomes.

## Acceptance gates
- [ ] Python asset tests pass.
- [ ] Both decks parse and run in a named ngspice version.
- [ ] DC transfer has inversion and stable endpoints.
- [ ] Transient output switches and settles.
- [ ] Delay and supply-power metrics are computed from normalized simulator data.
- [ ] Simulator version, logs, outputs and limitations are recorded.

## Current status
Assets authored; simulator and test execution not performed by this commit. This is a behavioral-surrogate demonstration only, not validation of vertical device electrostatics, physical stacking, calibrated compact models, layout, DRC/LVS, TCAD correlation, silicon behavior or foundry qualification.
