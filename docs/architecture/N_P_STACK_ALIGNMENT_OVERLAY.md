# N/P stack alignment and overlay

Define overlay as a vector between tier-specific pattern coordinate systems:
Delta = (DeltaX, DeltaY, DeltaZ). Keep systematic offset, local variation and
measurement uncertainty separate.

Required checks:
1. Gate-to-channel enclosure for each tier.
2. N-to-P channel centerline displacement.
3. Source/drain contact landing margin.
4. Gate-cut and isolation separation.
5. Minimum dielectric thickness under worst-case overlay.
6. Sensitivity of inter-tier capacitance to tier spacing.

Use deterministic corner sweeps first, then statistical sampling only when
process distributions and correlations are justified by data. Do not assign
manufacturing overlay limits without process capability evidence.
