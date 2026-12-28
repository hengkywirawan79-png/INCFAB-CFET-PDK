# Batch 6 reduced-order equation reference

## Electrostatic screening approximation
lambda = sqrt(t_ox * L_ch)
k_couple = min(1, s * exp(-gap/lambda))
V_g,eff = V_g + k_couple * V_other

Here s is a calibration factor. This is a sensitivity model, not a solution of
the coupled Poisson equation.

## Quantum correction placeholder
Delta V_th = A_q / t_ch^2
A_q must be fitted to a quantum-mechanical calculation or measurement. This
formula is not universal and does not replace Schrödinger-Poisson analysis.

## Interlayer capacitance
C = epsilon_0 * k * A_overlap / gap, before fringe correction.

## Thermal network
T_i = T_ambient + sum_j(R_theta,ij * P_j).

## Correlated process variation
x = mu_x + sigma_x*z1
y = mu_y + sigma_y*(rho*z1 + sqrt(1-rho^2)*z2).

All equations are reduced-order placeholders until their parameters and validity
ranges are established from process-specific evidence.
