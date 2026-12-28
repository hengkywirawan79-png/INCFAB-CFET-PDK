# INCFAB-CFET-PDK 0.1.0 research candidate

## Purpose

Package the repository's CFET architecture, analytical modeling, process-integration concepts, layout utilities, characterization and reliability research artifacts into a traceable software research release candidate.

## Included

- N-type and P-type nanosheet device descriptions and complementary stack definition.
- Analytical and preliminary compact-model research code.
- Preliminary Verilog-A and simulator-oriented SPICE templates.
- Conceptual geometry, layout and physical-verification utilities.
- Process-flow architecture, variability, characterization and reliability models.
- Configuration, consistency and regression scaffolding.

## Explicit exclusions

This release is not a foundry PDK, production compact-model kit, mask set, process recipe, qualified design-rule manual, or manufacturing package. No commercial-node equivalence is claimed. Device dimensions, layer identifiers, process corners and model coefficients require process-owner review and calibration.

## Release gate

Before tagging a public release, the maintainer should: select and add a license; pin supported Python versions and dependencies; execute the full test suite; fix failures; run named SPICE/Verilog-A simulators; archive logs and raw results; validate schemas; and review all provenance and third-party licensing.

## Reproducibility

Run commands from the repository root. Capture commit SHA, Python version, operating system, dependency versions, command line, stdout/stderr and generated outputs. Never replace missing execution evidence with an authored test file.
