# CFET stack thermal path geometry

Map heat-flow regions from each channel tier through source/drain, gate,
inter-tier dielectric, contacts, local interconnect and substrate. Each region
requires geometry, thermal conductivity, interface thermal resistance and
temperature-dependence metadata.

For a one-dimensional first estimate, R_th = thickness/(k * area). This
approximation omits spreading resistance, anisotropy and interface effects.
Use a three-dimensional thermal solver for credible tier-to-tier temperature
gradients and transient thermal impedance.

Report separate n-tier and p-tier thermal impedances, mutual thermal coupling,
peak-temperature location and sensitivity to inter-tier dielectric thickness.
