# Batch 4 — Continuous Current, Charge, and Small-Signal Framework

**Status:** Exploratory analytical implementation; not calibrated or signoff-ready.

## Continuous current
The unified model uses an EKV-inspired difference of squared softplus terms:

Id = Is { ln[1+exp((VGS-VTH)/(2nVT))]^2 - ln[1+exp((VGS-VTH-VDS)/(2nVT))]^2 }

with Is = 2 n mu Cox (W/L) VT^2. This provides a smooth transition between weak and strong inversion for the idealized channel expression. The implementation adds optional first-order DIBL and channel-length modulation.

This is an EKV-inspired research equation, not the full EKV model.

## Charge
A simple intrinsic inversion-charge estimate is partitioned between drain and source. Gate charge is set to balance channel charge; body charge is zero in this first abstraction. Total terminal charge is conserved by construction.

The drain partition is heuristic, not a rigorous Ward-Dutton integration. Overlap, fringing, depletion, junction, and gate charges are omitted.

## Small-signal parameters
gm and gds are central finite differences of signed drain current. Results depend on step size and operating point. A later implementation should compare finite differences with analytic derivatives and perform step-size convergence tests.

## Contact resistance
A lumped total series resistance is split equally between source and drain and solved by fixed-point iteration. This is a simplified approximation; asymmetric contacts and access-region physics are not represented.

## Electrothermal feedback
A single steady-state thermal node updates temperature from P*Rth. No transient thermal impedance or spatial heat flow is modeled.

## Known limitations
No calibrated CFET geometry, quantum confinement, ballistic transport, charge-conserving dynamic compact-model formulation, complete terminal capacitance matrix, or foundry process data. Use only for algorithm development and research exploration.
