# Interlayer capacitance estimate

The baseline estimate is

`C_inter = epsilon_0 * k * A_overlap / gap`.

Inputs are effective dielectric constant, overlap area, and separation. This is
a parallel-plate estimate only. It omits fringing fields, conductor depletion,
frequency dispersion, dielectric interfaces, and distributed routing effects.
Use it for sensitivity sweeps, not layout extraction or signoff. Compare against
3-D electrostatic TCAD and extracted capacitance from dedicated structures.
