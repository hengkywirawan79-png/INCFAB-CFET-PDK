# Batch 14 validation

- Import CSG descriptors into a named CAD kernel and perform Boolean operations.
- Verify no self-intersections, sliver faces, invalid shells or non-manifold solids.
- Confirm gate metal is separated from channel by continuous dielectric.
- Verify source/drain epitaxy connectivity and tier isolation.
- Sweep overlay and process-bias corners for minimum clearances.
- Compare generated volumes and surfaces with independent CAD calculations.
- Validate quantum corrections against Schrödinger-Poisson references.
- Validate interface trap parameters against C-V/conductance characterization.

Current code emits descriptors and simple bounding-box checks only. It does not
perform exact Boolean geometry, field solving, quantum simulation or reliability
qualification. Tests are authored; execution and simulator correlation remain
open.
