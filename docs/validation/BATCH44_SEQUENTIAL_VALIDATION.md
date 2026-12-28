# Batch 44 — CFET sequential cells

## Deliverables
- Level-sensitive D latch (DLATCH).
- Positive-edge master/slave D flip-flop (DFF).
- Positive-edge D flip-flop with active-low asynchronous clear (DFFR).
- Four-bit register macro (REG4).

## Topology
The latch uses a NAND-based gated SR structure. DFF uses two latches: master transparent while CLK is low, slave transparent while CLK is high. DFFR distributes active-low reset to both latch stages. REG4 instantiates four DFFR cells with common clock and reset.

## Run
From repository root:
```bash
mkdir -p results/batch44
python -m unittest tests/unit/test_batch44_sequential_assets.py -v
ngspice -b tests/spice/cfet_dlatch_transient.cir
ngspice -b tests/spice/cfet_dffr_transient.cir
ngspice -b tests/spice/cfet_reg4_transient.cir
```

## Acceptance criteria
- [ ] Python asset tests pass.
- [ ] All ngspice decks parse and execute.
- [ ] Latch transparent/hold behavior verified.
- [ ] DFF captures on rising edge, not falling edge.
- [ ] Active-low reset asynchronously clears Q.
- [ ] REG4 captures all four bits correctly.
- [ ] Setup/hold, recovery/removal and clock-to-Q are characterized before timing-library use.

## Important limitations
All cells are hierarchical demonstrations built from the existing Batch 43 logic primitives and reduced-order behavioral CFET surrogate. The asynchronous reset topology is a proposed logic implementation and requires simulation review. No calibrated compact model, transistor sizing optimization, timing characterization, layout, DRC/LVS, parasitic extraction, TCAD correlation, silicon validation or foundry qualification is claimed.
