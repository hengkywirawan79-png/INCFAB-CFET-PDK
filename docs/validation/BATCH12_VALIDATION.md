# Batch 12 validation

## Structural validation
- Validate geometry JSON against the geometry schema.
- Verify exactly one n tier and one p tier.
- Confirm all region IDs are unique and all material references resolve.
- Check that each region has a defined physical extent before mesh generation.
- Check doping species and units against the selected simulator.

## Numerical validation
- Perform at least three mesh levels.
- Compare terminal current, integrated charge and peak electric field.
- Require declared convergence tolerances and preserve raw results.
- Check charge balance and current continuity at contacts.

## Tool validation
Select a named TCAD simulator and version. Build a vendor-specific adapter,
compile/run a minimal structure, inspect mesh and material assignments, then
run equilibrium and bias sweeps. Archive scripts, logs and structure files.

The current Batch 12 generator creates an abstract region manifest only. It
does not create physical solid geometry, a finite-element mesh or executable
vendor-specific TCAD input.
