# Advanced Device-Physics Effects — Batch 3

**Status:** First-order analytical research extensions. Not calibrated or validated.

## Implemented approximations
- Subthreshold conduction: exponential weak-inversion approximation using swing and thermal voltage.
- DIBL: first-order threshold reduction, VTH_eff = max(0, VTH0 - eta_DIBL * VDS).
- Mobility degradation: mu_eff = mu0 / (1 + theta * VOV).
- Velocity saturation: approximate transition voltage based on vsat * L / mu.
- Channel-length modulation: first-order output-current multiplier above the saturation transition.
- Gate capacitance: intrinsic oxide-area estimate Cox * W * L.
- Self-heating: single-node steady-state Tj = Tamb + P * Rth.

## Important limitations
These effects are decoupled approximations. Their parameters may be correlated in real devices. The model omits detailed electrostatics, nonlocal transport, ballistic/quasi-ballistic effects, quantum confinement, interface traps, gate leakage, GIDL, BTBT, contact resistance, distributed thermal networks, and charge-conserving terminal capacitances.

The subthreshold and strong-inversion expressions are not guaranteed to be continuous at their boundary. This is a known limitation and must be resolved before the model is used for circuit simulation.

## Calibration requirements
Each parameter needs a source dataset, geometry, bias range, temperature, extraction method, uncertainty, and evidence status. Never tune multiple correlated effects against one curve without an identifiability plan.
