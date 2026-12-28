# Stacked CFET research model

`incfab_cfet_stack.py` adds a first-order model of vertical nFET/pFET interaction.

## Included
- Separate n-channel and p-channel current kernels.
- User-set cross-device electrostatic coupling factors.
- Parallel-plate interlayer capacitance estimate.
- Shared first-order thermal feedback.
- Temperature-dependent mobility scaling.

## Deliberate limitations
This is a conceptual exploration model, not a compact model for signoff. The
current kernel is square-law and does not include calibrated short-channel
physics, quantum confinement, band-to-band tunnelling, process corners, detailed
contact networks, transient charge conservation, or self-consistent field
solutions. Coupling factors are phenomenological inputs, not extracted constants.
The thermal estimate is a lumped approximation. No claim of CFET performance
or manufacturability follows from these equations.
