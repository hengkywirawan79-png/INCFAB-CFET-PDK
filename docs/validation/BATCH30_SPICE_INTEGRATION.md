# Batch 30 — SPICE integration and compact-model verification assets

## Added files
- models/spice/incfab_cfet_subckt.spice: reduced-order SPICE behavioral surrogate.
- tests/spice/cfet_dc_transfer.cir: transfer sweep.
- tests/spice/cfet_output.cir: output sweep.
- tests/spice/cfet_ac.cir: small-signal AC template.
- tests/spice/cfet_transient.cir: transient switching template.
- tools/spice/compare_python_spice.py: aligned CSV trace comparison.
- tools/spice/validate_veriloga.py: basic static declaration checks.
- models/spice/README.md: simulator workflow and limitations.
- tests/unit/test_batch30_spice_assets.py: unit tests authored.

## Critical distinction
The SPICE subcircuit is a simplified behavioral surrogate, not a compiled Verilog-A model and not an implementation of the full Python compact model. The decks are templates and may require syntax/path adaptation for ngspice, Xyce, Spectre or another simulator. Static Verilog-A checks are not compilation.

## Verification status
No SPICE simulator was run. No Verilog-A compilation was performed. Unit tests are authored but not executed. No Python/SPICE correlation, AC accuracy, transient accuracy, TCAD correlation, silicon validation or foundry qualification is claimed. Select one simulator and reconcile equations, pin order, current directions and charge conventions before interpreting results.
