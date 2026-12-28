# INCFAB Compact Model Research

Batch 55 introduces an eight-terminal Verilog-A candidate and matching Python
reference evaluator. The model separates N and P channel branches and exposes
independent gate controls and an inter-tier gate coupling term.

The candidate is not calibrated. Do not use it for PPA claims, signoff, foundry
handoff, or silicon predictions. Its current equations are simplified and its
charge model is incomplete. Series resistance parameters are reserved but not
yet implemented in the equations.

Use `pdk/models/extraction_dataset_schema.json` to structure TCAD or measured
data. Preserve device, process, geometry, temperature, provenance, and
uncertainty. Never relabel synthetic or placeholder values as measured data.

The Verilog-A source has not been compiled, and no SPICE/Verilog-A simulator
validation has been performed.
