# CFET 3D reference geometry

## Scope
This document defines a parameterized research geometry for a vertically stacked
n/p nanosheet CFET. It is a structure-generation specification, not a process
recipe or foundry design rule set.

## Coordinate convention
- X: source-to-drain transport direction.
- Y: nanosheet width direction.
- Z: vertical stack direction.
- The n-device and p-device occupy separate vertical tiers.
- The gate surrounds each channel sheet on four sides where the selected
  integration permits a gate-all-around structure.

## Required parameters
Gate length, sheet width, sheet thickness, sheet count per tier, vertical
inter-sheet spacing, n/p tier separation, inner-spacer length, outer-spacer
length, gate dielectric thickness, metal-gate thickness, source/drain extension
length, contact dimensions, isolation thickness and overlay offsets.

## Geometry bookkeeping
Every dimension must carry SI units and a source classification:
assumption, literature, TCAD-derived, or measured. Distinguish drawn dimensions
from final physical dimensions. Include process bias and uncertainty as separate
fields rather than silently modifying nominal dimensions.

## Cross-section deliverables
Generate X-Z and Y-Z cross-sections through channel, inner spacer, source/drain,
gate and inter-tier dielectric. Report volume, surface area and minimum
separation for each material region. Flag intersections and non-manifold solids.
