# INCFAB TCAD preparation layer

This directory contains solver-neutral input templates and a region manifest
generator. It does not generate a meshed 3D device, calibrated material models,
or a runnable Sentaurus/ATLAS/COMSOL deck.

## Current assets
- `materials/material_database.json`: illustrative material placeholders.
- `doping_profiles.json`: uncalibrated profile templates.
- `mesh_policy.json`: initial refinement priorities.
- `boundary_conditions.json`: terminal and outer-boundary template.
- `cfet_structure_generator.py`: abstract region manifest generation.
- `export_tcad_manifest.py`: JSON export utility.

## Run
From this directory:
`python export_tcad_manifest.py geometry.json output_manifest.json --materials materials/material_database.json`

The geometry JSON must follow `models/geometry/cfet_geometry_schema.json`.
A vendor adapter must map the manifest to the chosen TCAD tool's syntax and
verify contacts, interfaces, meshing and physical models.
