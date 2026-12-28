# Batch 43 — AND2, OR2 and XOR2 implementation

## Objective
Extend the NAND2/NOR2 research primitives into AND2, OR2 and XOR2 logic cells using hierarchical SPICE subcircuits.

## Architecture
- AND2 = NAND2 + inverter.
- OR2 = NOR2 + inverter.
- XOR2 = four-NAND network.

The reusable wrappers are in models/spice/incfab_logic_primitives.spice. All wrappers ultimately instantiate the existing INCFAB_CFET_RESEARCH behavioral subcircuit.

## Run
From repository root:
```bash
mkdir -p results/batch43
python -m unittest tests/unit/test_batch43_logic_assets.py -v
ngspice -b tests/spice/cfet_and2_transient.cir
ngspice -b tests/spice/cfet_or2_transient.cir
ngspice -b tests/spice/cfet_xor2_transient.cir
```

## Expected truth tables
| A | B | AND2 | OR2 | XOR2 |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

## Acceptance
- [ ] Python asset tests pass.
- [ ] All three ngspice decks parse and run in a recorded version.
- [ ] Outputs match truth tables after settling.
- [ ] Internal nodes settle without floating-node or convergence warnings.
- [ ] Delay, output transition and supply-energy data are captured.
- [ ] Model and topology limitations are recorded.

## Limitations
These are hierarchical logic demonstrations using the existing behavioral surrogate. They are not transistor-level silicon characterization or a calibrated CFET compact model. No physical layout, DRC/LVS, PEX, TCAD correlation, silicon validation or foundry qualification is claimed. Batches 41 and 42 simulation status remains unchanged.
