# Interface trap model specification

For interface trap density Dit(E), the charge contribution is obtained by
integrating occupied donor-like and acceptor-like states over energy. A
simplified discrete-state representation is:

Qit = q * sum_k Dit_k * DeltaE_k * (f_k - f_ref,k) * s_k

where f_k is the Fermi occupancy and s_k encodes the chosen donor/acceptor
charge convention. The sign convention must be declared and tested against
the simulator's interface-charge definition.

Required data: Dit(E), capture/emission cross sections where transient traps
are modeled, interface location, temperature, reference occupancy and
energy-level distribution. Fixed oxide charge must be represented separately.

Validate against measured C-V/conductance data or calibrated interface
characterization. Do not infer Dit from arbitrary fitting to Id-Vg alone.
