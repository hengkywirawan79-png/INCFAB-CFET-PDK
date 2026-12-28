# Threshold-Voltage Reference Model

The initial model accepts a threshold magnitude VTH0 and an optional body-effect coefficient gamma.

VTH = VTH0 + gamma [sqrt(Phi + VSB*) - sqrt(Phi)]

where Phi is the positive reference surface-potential term and VSB* is polarity-normalized source-to-body bias.

This is a simplified body-effect expression. The exact definition of Phi, gamma extraction, body terminal convention, and applicability must be aligned with the selected device architecture before calibration.

## Not included
Short-channel threshold roll-off, drain-induced barrier lowering, quantum confinement, work-function granularity, interface traps, fixed charge, and process variability.

Do not populate VTH0 or gamma with claimed process values without a documented source and extraction conditions.
