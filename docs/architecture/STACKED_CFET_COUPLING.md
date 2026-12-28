# Vertical CFET coupling specification

## Physical abstraction
Represent the vertically stacked complementary pair as two channel devices
sharing a stack-level environment. Do not assume that the two channel devices
are electrically independent merely because separate current equations exist.

## Coupling paths
1. Electrostatic: field penetration and inter-device potential interaction.
2. Capacitive: overlap and fringing capacitance between stacked conductors.
3. Thermal: shared heat-spreading path and local temperature rise.
4. Interconnect: shared source/drain routing, vias, and contact access.
5. Variability: correlated shifts from common process steps and local geometry.

## Model status
The current implementation includes phenomenological electrostatic coefficients,
a parallel-plate capacitance estimate, lumped shared thermal feedback, and a
placeholder series-resistance parameter. It does not solve Poisson's equation
or derive coupling from calibrated geometry. Each coefficient must eventually
be extracted from 3-D TCAD and measured test structures.
