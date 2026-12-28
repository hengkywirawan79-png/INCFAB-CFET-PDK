# PDK Scope and Requirements — Batch 1

**Status:** Draft research specification; not foundry-qualified.

## Purpose
Define a traceable exploratory CFET PDK framework, not a fabrication recipe.

## In scope
- Stacked complementary nFET/pFET architecture vocabulary.
- Parameter definitions, units, and provenance.
- Analytical/compact-model plan and interfaces.
- Simulation, verification, calibration, and validation planning.
- Conceptual layout and rule categories.

## Out of scope
- Production process recipe or process windows.
- Claims of silicon performance, yield, reliability, or node equivalence.
- Qualified foundry DRC/LVS decks, PCells, or tapeout collateral.

## Requirements
| ID | Requirement | Evidence |
|---|---|---|
| REQ-001 | Parameters specify symbol, unit, definition, provenance. | Registry |
| REQ-002 | nFET and pFET behavior are represented separately. | Model docs |
| REQ-003 | Assumptions and validity limits are explicit. | Model spec |
| REQ-004 | DC, transient, and small-signal tests are planned. | Test plan |
| REQ-005 | Claims are tagged proposed/analytical/simulated/measured. | Evidence ledger |
| REQ-006 | No uncalibrated parameter is called silicon-calibrated. | Review |
| REQ-007 | Thermal, parasitic, variability, reliability risks are tracked. | Risk register |

## Evidence labels
PROPOSED: hypothesis/specification. ANALYTICAL: equation-derived. SIMULATED: tool-generated with conditions. MEASURED: physical measurement. QUALIFIED: reviewed against explicit qualification criteria.

## Gates
R0 requirements review; R1 equations/unit checks; R2 executable model tests; R3 simulator cross-check/calibration evidence; R4 experimental validation when data exist.
