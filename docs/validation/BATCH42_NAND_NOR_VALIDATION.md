# Batch 42 — NAND2 and NOR2 implementation

## Objective
Define complementary two-input logic networks and transient SPICE testbenches using the repository's existing research behavioral subcircuit.

## Deliverables
- NAND2_X1_BATCH42_TOPOLOGY.json — series N-tier and parallel P-tier network.
- NOR2_X1_BATCH42_TOPOLOGY.json — parallel N-tier and series P-tier network.
- cfet_nand2_transient.cir — four input combinations over a periodic pattern.
- cfet_nor2_transient.cir — four input combinations over a periodic pattern.
- batch42_logic_conditions.json — illustrative conditions and truth tables.
- test_batch42_logic_assets.py — static structure tests.

## Instance pin order
DN SN GN BN DP SP GP BP. Two surrogate instances are used per cell. Each instance contributes an N-branch and a P-branch; their terminals are wired to form the standard complementary topology.

## Run
From repository root:
1. Create results/batch42.
2. Run Python tests with unittest discovery for tests/unit/test_batch42_logic_assets.py.
3. Run ngspice -b tests/spice/cfet_nand2_transient.cir.
4. Run ngspice -b tests/spice/cfet_nor2_transient.cir.
5. Inspect output waveforms against the declared truth tables.

## Expected truth tables
| A | B | NAND2 Y | NOR2 Y |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

## Acceptance gates
- [ ] Static tests pass.
- [ ] Both ngspice decks parse and execute in a recorded simulator version.
- [ ] Output levels agree with the truth tables after settling.
- [ ] No unintended floating internal node or convergence failure.
- [ ] Rise/fall delay and supply energy are measured from simulator output.
- [ ] Evidence and limitations are recorded.

## Limitations
The underlying model is the existing reduced-order behavioral surrogate, not a calibrated compact CFET model. Input patterns and device parameters are illustrative. No extracted parasitics, process corners, physical layout, DRC/LVS, TCAD correlation, silicon validation or foundry qualification are claimed. Batch 41 simulation also remains pending; Batch 42 assets do not imply Batch 41 passed.
