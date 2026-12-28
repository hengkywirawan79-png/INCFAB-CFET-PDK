# Baseline Long-Channel Equations

**Status:** Analytical reference; not calibrated to CFET silicon.

Use polarity-normalized variables. Let s=+1 for nFET and s=-1 for pFET:

- VGS* = s(VG - VS)
- VDS* = s(VD - VS)
- VSB* = s(VS - VB)

The threshold magnitude with a simple body-effect term is:

VTH = VTH0 + gamma [sqrt(2 phi + VSB*) - sqrt(2 phi)]

For the code implementation, the parameter named surface_potential_v represents the adopted positive radicand reference; its convention must be kept consistent when comparing data.

Temperature-adjusted mobility:

mu(T) = mu_ref (T/T_ref)^(-m)

Transconductance factor:

beta(T) = mu(T) Cox (W/L)

Overdrive:

VOV = VGS* - VTH

For VOV <= 0 or VDS* = 0, the baseline strong-inversion current is zero.

Linear region, 0 < VDS* < VOV:

ID* = beta [VOV VDS* - (VDS*)^2/2]

Saturation region, VDS* >= VOV:

ID* = beta VOV^2/2

The signed drain-terminal current is ID = s ID* under the repository convention.

## Assumptions and omissions
Gradual-channel approximation, constant effective mobility at each temperature, long channel, strong inversion, no channel-length modulation, no DIBL, no velocity saturation, no subthreshold conduction, no quantum confinement, no self-heating, no contact/access resistance, and no stack interaction. This model must not be extrapolated to advanced-node performance.
