# Batch 25 — TCAD geometry integration

## Deliverables
- models/tcad/box_boolean.py: AABB intersection and six-fragment box subtraction.
- models/layout/polygon_extrusion.py: polygon-to-prism extrusion.
- models/layout/cfet_solid_builder.py: material-tagged box-region assembly from the reference cell.
- models/layout/conformal_gate_surface.py: sampled rectangular wrap-surface scaffold.
- models/layout/shared_epitaxy_solid.py: simplified shared source/drain envelope.
- models/tcad/material_interface_regions.py: material mapping and candidate overlap screen.
- models/tcad/adaptive_mesh_regions.py: local mesh-size constraints.
- models/tcad/geometry_export_adapter.py: solver-neutral JSON manifest.
- tests/unit/test_batch25_tcad_geometry.py: unit tests authored.

## Limitations
Boolean operations apply only to axis-aligned boxes. Polygon extrusion creates a prism descriptor, but the Boolean engine does not operate on arbitrary prisms. The gate surface scaffold does not guarantee a closed manifold. Shared epitaxy is an envelope, not a growth model. Pairwise overlaps are topology-conflict candidates, not extracted physical interfaces.

The export adapter creates a descriptor only. It does not generate a volume mesh, vendor-specific solver deck, contacts, calibrated materials, or a converged device solution.

## Validation status
Tests are authored but not executed. No TCAD correlation, process qualification, silicon validation, tapeout readiness, or foundry sign-off is claimed.
