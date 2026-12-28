# Batch 33 — conceptual physical layout integration

## Added
- Physical architecture manifest with independent N/P gates and selectable source/drain topology.
- Explicitly illustrative layout constraint set and default geometry parameters.
- 2-D CFET cell projection generator.
- GDSII stream export using the repository's existing writer.
- Constraint checker for selected geometry invariants.
- Explicit logical terminal connectivity export.
- GDSII framing inspector wrapper.
- Unit tests authored.

## Geometry and topology
The generator places separate N/P active projections and separate G_N/G_P gate rectangles. It defaults to separate tier source/drain contacts. Shared epitaxy is recorded as an optional architectural mode only; no shared diffusion geometry is generated or physically justified here.

## Verification limits
The GDSII writer and inspector provide basic record framing and rectangular boundary export. They do not validate full GDSII compliance, hierarchy, polygon booleans, mask coloring, process layers, electrical connectivity, LVS, parasitic extraction, or foundry DRC. The 2-D projections do not represent actual vertical z separation or conformal gate surfaces. Constraint values are illustrative software checks, not fabrication rules. Tests authored, not executed; no GDS viewer or EDA tool was run.
