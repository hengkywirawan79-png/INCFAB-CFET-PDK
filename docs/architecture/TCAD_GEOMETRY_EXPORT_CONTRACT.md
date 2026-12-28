# TCAD geometry export contract

Geometry exporters must consume SI-coordinate primitives with explicit
material IDs, tier labels, region types and source provenance. They must
preserve device polarity and terminal associations.

Required export checks:
- all material IDs resolve;
- all solids have positive volume;
- no unintended overlaps or zero-thickness faces;
- gate dielectric fully separates gate metal from semiconductor;
- source/channel/drain connectivity is preserved;
- n/p tier separation meets the specified geometry;
- mesh quality and minimum feature resolution are reported.

Exporters must emit a manifest containing input hashes, CAD kernel and version,
Boolean repair log, mesh generator and version, element statistics, and warnings.
A successful file export is not proof of physical correctness.
