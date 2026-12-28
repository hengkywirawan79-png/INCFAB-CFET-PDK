# Spacer geometry and parasitics

Model inner spacers at the channel-to-source/drain transition and outer spacers
adjacent to the gate region. Track each spacer's length, height, width,
dielectric material, permittivity and corner rounding.

Electrical consequences:
- Inner-spacer geometry affects gate-to-source/drain fringe capacitance.
- Spacer length contributes to access resistance and underlap.
- Dielectric constant and three-dimensional shape affect fringe fields.
- Etch variation can change both capacitance and source/drain access geometry.

Do not use a single lumped overlap capacitance as a substitute for extracted
3D fields when producing predictive PDK data.
