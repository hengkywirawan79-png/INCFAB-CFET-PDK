# Batch 16 — Coupled semiconductor equations

For electrostatic potential phi, electron density n and hole density p, the steady-state system is:

- Poisson: div(epsilon grad(phi)) = -rho
- Electron continuity: div(Jn) = q(G-R)
- Hole continuity: div(Jp) = -q(G-R)

The Scharfetter-Gummel edge flux uses the Bernoulli function B(x)=x/(exp(x)-1), evaluated with small-argument series and asymptotic branches. The provided helper is a discretization primitive, not a complete calibrated current model.

The Gummel driver is an orchestration shell: caller-supplied Poisson, electron and hole subsolvers must provide physically consistent residuals, boundary conditions, units and convergence behavior. The coupled Newton wrapper likewise expects a complete residual/Jacobian from the caller. No fully coupled CFET equations are assembled automatically in this batch.
