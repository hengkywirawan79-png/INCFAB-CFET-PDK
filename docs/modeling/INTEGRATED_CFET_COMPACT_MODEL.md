# Integrated CFET compact model — research release

The Python reference model combines a smooth inversion current kernel, polarity
normalization, a first-order series-resistance iteration, four-terminal charge
bookkeeping, and numerical small-signal derivatives.

## Current kernel
A softplus function smooths the inversion transition:
u(v) = n*V_T*ln(1 + exp((v-V_th)/(n*V_T)))
and I_D = beta/2 * (u(V_GS)^2 - u(V_GS-V_DS)^2).
The implementation uses a user-specified slope voltage rather than deriving
thermal voltage and ideality factor. This is an EKV-inspired reduced-order
equation, not a complete EKV model.

## Charge
Intrinsic gate charge is approximated from overdrive and split equally between
source and drain. Overlap charges are included and body charge closes the sum
to zero for each device. This guarantees algebraic charge conservation but is
not a physically calibrated Ward-Dutton charge partition. Dynamic terminal
currents are not yet implemented.

## Series resistance
A damped fixed-point iteration estimates internal gate/drain biases. Convergence
and accuracy must be checked over the intended bias domain; no guarantee is
made for all parameter combinations.

## Limitations
No calibrated short-channel electrostatics, quantum model, leakage, GIDL,
BTBT, noise, NQS, self-heating feedback, process corners, or reliability
mechanisms. Do not use for tapeout or signoff.
