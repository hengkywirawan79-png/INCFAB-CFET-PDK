# Verilog-A models

`incfab_cfet_stack.va` is a preliminary behavioral stub, not a production
compact model. The Python reference implementation is currently the primary
equation sandbox. A simulator-specific Verilog-A implementation must preserve
the selected current and charge equations, implement terminal charge with
`ddt(Q)`, and pass DC/AC/transient cross-checks against the Python reference.
Validate syntax and convergence in each target simulator separately.
