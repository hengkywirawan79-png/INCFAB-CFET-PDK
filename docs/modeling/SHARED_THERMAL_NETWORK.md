# Shared thermal network

The first-order estimate uses `delta_T = R_th * P_total`, where the two
stacked devices contribute to a common local power term. Mobility is then
scaled with a power-law temperature factor.

This single-node approximation cannot resolve vertical temperature gradients,
anisotropic thermal conductivity, interface thermal resistance, transient
thermal impedance, or heat flow into contacts and BEOL. Replace it with a
multi-node RC network or calibrated electrothermal TCAD before predictive use.
