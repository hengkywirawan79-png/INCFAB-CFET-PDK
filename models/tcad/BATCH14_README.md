# Batch 14 advanced CFET geometry

This batch adds CSG-style channel/gate descriptors, shared source/drain
epitaxy envelopes, inner-spacer descriptors, bounding-box diagnostics,
mesh-ready manifest packaging, and quantum/interface-trap model specifications.

The geometry remains an intermediate representation. Exact Boolean operations,
rounded corners, topology repair and mesh generation require a downstream CAD
kernel. Material, epitaxy, quantum and interface-trap inputs require calibration.

Tests are authored but have not been executed in the target repository runtime.
