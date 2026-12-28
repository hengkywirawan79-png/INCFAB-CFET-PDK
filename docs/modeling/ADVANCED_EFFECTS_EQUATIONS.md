# Advanced Effects — Equation Reference

All voltages are polarity-normalized; current magnitudes are nonnegative before applying the terminal sign.

## DIBL
VTH_eff = max(0, VTH0 - eta_DIBL * VDS).

## Mobility degradation
mu_eff = mu0 / (1 + theta * max(VOV, 0)).

## Velocity-saturation transition
VDSAT = min(VOV, vsat * L / mu_eff).

The current uses the square-law expression up to VDSAT and holds the channel-charge term at VDSAT thereafter.

## Channel-length modulation
ID = ID,sat * [1 + lambda * max(VDS - VDSAT, 0)].

## Subthreshold
A first-order exponential model uses n = max(1, S/[ln(10) VT]) and an exponential dependence on (VGS - VTH)/(n VT), with a finite drain-bias factor.

## Gate capacitance
Cgate,area = Cox W L. This is only an area estimate, not a full terminal-charge model.

## Self-heating
Tj = Tamb + P Rth for a single steady-state thermal node.

These equations are engineering approximations. Parameter extraction and validation against independent data are required before predictive use.
