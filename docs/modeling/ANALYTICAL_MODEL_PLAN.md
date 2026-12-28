# Analytical Model Plan

**Status:** Plan only; not a calibrated compact model.

## Layers
1. Electrostatics and gate-channel control.
2. Transport law (mobility and/or velocity saturation) selected explicitly.
3. Continuous current formulation across operating regions.
4. Terminal charge model satisfying conservation.
5. Capacitance derived from charge where feasible.
6. Contact/access resistance and interconnect parasitics as separate blocks.
7. Optional self-heating thermal state.
8. Variability distributions with correlation assumptions.

## Minimum behavior
Correct terminal signs; continuity near region boundaries; stable zero-bias behavior; charge conservation; explicit validity limits; separate nFET/pFET parameter sets.

## Sequence
A. Sign conventions and unit tests. B. Simple long-channel reference. C. Add short-channel effects with sourced equations. D. Charge/capacitance. E. Parasitics and thermal coupling. F. Compare against archived reference data or TCAD.

Parameters are not calibrated unless the dataset and objective function are archived.