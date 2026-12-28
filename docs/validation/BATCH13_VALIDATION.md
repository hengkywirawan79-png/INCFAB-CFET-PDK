# Batch 13 validation

## Geometry
- Confirm coordinate axes and tier ordering.
- Check every primitive has positive dimensions.
- Detect overlaps, unintended gaps and invalid dielectric shells.
- Boolean-union and repair solids in a geometry engine.
- Verify dimensions and volumes against independent CAD measurements.

## Doping and equations
- Verify concentration units and species mapping.
- Compare analytic profiles against reference values.
- Confirm solver sign conventions for current and continuity equations.
- Check equilibrium charge neutrality and terminal current balance.

## Numerical TCAD
- Run mesh refinement with at least three meshes.
- Check convergence of Id, Vth, SS, DIBL, peak field and charge.
- Verify contact and interface boundary conditions.
- Compare classical drift-diffusion with quantum-corrected treatment.

The Batch 13 code creates box primitives and analytic profile functions only.
It does not create a mesh, solve Poisson/drift-diffusion equations, or validate
device performance.
