# INCFAB-CFET-PDK research platform

This directory defines the first organized PDK-facing configuration layer. It is a research package, not a foundry-qualified technology.

## Structure
- devices/: logical N-tier, P-tier and stacked CFET device definitions.
- cells/: parameterized schematic-level example cells.
- technology/: logical layer identifiers and process-stack assumptions.
- corners/: illustrative model-card/corner selection.
- symbols/: logical terminal mapping.
- design_rules/: geometry placeholders; null limits remain unqualified.

## Units and conventions
All physical dimensions use SI units (metres), electrical quantities use SI units, and temperature uses kelvin. Device terminal order is explicit in each device file. Do not infer physical pin access or shared source/drain topology from the logical symbol alone.

## Installation/use
Treat this directory as a configuration source. A simulator or layout tool adapter must translate these JSON descriptions into its own library, symbol, layer, and model syntax. No universal EDA import format is claimed.

## Qualification warning
Layer numbers, layer purposes, stack dimensions, corners and device parameters are logical placeholders unless independently established by a process integration team. They are not mask-layer assignments, process recipes, minimum design rules or manufacturing capability statements.
