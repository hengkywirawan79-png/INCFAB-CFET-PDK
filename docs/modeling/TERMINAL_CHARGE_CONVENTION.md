# Terminal charge conventions

Each device uses four terminals: gate, drain, source, and body. The Python
reference returns terminal charges in coulombs. The algebraic invariant is
Qg + Qd + Qs + Qb = 0 for each device.

The current intrinsic approximation assigns half of the channel charge to
source and half to drain. This is a placeholder. A production compact model
requires a physically justified charge partition, continuous derivatives,
bias-dependent capacitance matrix, and transient terminal currents computed
from dQ/dt. The capacitance matrix must satisfy charge-conservation and
reference-invariance checks.
