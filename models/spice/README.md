# INCFAB SPICE integration assets

The incfab_cfet_subckt.spice file is a simulator-oriented behavioral surrogate. It is separate from the Verilog-A implementation and does not reproduce the full Python model's source/drain-symmetric current law, series resistance, terminal-charge partition, body effects or electrothermal feedback.

## Decks
- tests/spice/cfet_dc_transfer.cir: gate transfer sweep.
- tests/spice/cfet_output.cir: drain output sweep.
- tests/spice/cfet_ac.cir: small-signal AC template.
- tests/spice/cfet_transient.cir: transient gate pulse.

## Workflow
1. Select a simulator and record its exact version.
2. Compile models/verilog-a/incfab_cfet_unified.va using its Verilog-A flow.
3. Create a simulator-specific wrapper with the exact eight-terminal pin order.
4. Run DC, AC and transient decks and preserve logs and raw data.
5. Export Python and simulator traces as CSV with bias_v,current_a columns.
6. Compare aligned traces using tools/spice/compare_python_spice.py.

B-source expressions, parameter syntax, file paths and wrdata behavior vary by simulator. Decks are templates, not verified portable netlists.
