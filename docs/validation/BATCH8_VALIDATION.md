# Batch 8 validation plan

- Run Python tests from repository root and record interpreter and pytest versions.
- Compare numerical capacitance against independent finite differences.
- Verify terminal charge and displacement-current conservation.
- Check transient integration convergence versus timestep.
- Compare NQS response against a distributed-channel reference.
- Calibrate subthreshold slope and leakage prefactor over temperature.
- Validate GIDL against device data; do not infer physical accuracy from the toy
  field proxy.
- Compile Verilog-A in the selected simulator and check all terminal currents.
- Cross-check Python and Verilog-A DC/AC/transient responses.

The code and test files are authored; this document does not claim tests have run.
