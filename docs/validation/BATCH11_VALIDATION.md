# Batch 11 physical geometry validation plan

## Software-level checks
- Validate JSON geometry against the schema.
- Check positive dimensions and valid n/p tier definitions.
- Check no unintended geometric intersections.
- Check minimum dielectric separation over overlay corners.
- Compare analytical area/perimeter metrics with independent CAD measurements.

## CAD/TCAD checks
Export parameterized 3D structures to the selected process/device simulator.
Confirm material region assignment, mesh quality, contacts, gate wrap and
boundary conditions. Run mesh-convergence studies.

## Evidence required
Archive geometry source, generator version, mesh settings, simulator version,
material models, overlay assumptions, output meshes and extracted metrics.

## Release boundary
The current files define a parameterization and first-order metric calculator.
They do not generate a validated fabrication structure, define process steps,
or establish manufacturable dimensions.
