# Batch 29 — compact CFET model integration

## Deliverables
- incfab_cfet_card_mapping.py: N/P card ingestion and first-order geometry-derived beta.
- incfab_cfet_multiterminal.py: eight-terminal DC interface (four terminals per tier).
- incfab_cfet_terminal_charge.py: N/P terminal charge and numerical capacitance matrix.
- incfab_cfet_dynamic_terminal.py: displacement-current and transient terminal-current helpers.
- incfab_cfet_intertier_parasitics.py: lumped inter-tier capacitance and equal/opposite charge/current.
- incfab_cfet_electrothermal_compact.py: iterative compact self-heating wrapper.
- incfab_cfet_process_corners.py: explicit illustrative process-corner transforms.
- incfab_cfet_unified.va: unified eight-terminal Verilog-A research module.
- tests/unit/test_batch29_compact_integration.py: unit tests authored.
  
## Integration conventions
The Python API names terminals g/d/s/b independently for N and P tiers. The DC current wrapper reports drain/source conduction currents and zero gate/body DC leakage; this is an explicit limitation. P-device voltage polarity is normalized by the underlying compact model. The terminal charge helper correctly selects the N or P branch and returns a four-terminal vector. Displacement currents are obtained from a finite-difference charge Jacobian.

## Critical limitations
The model-card beta mapping uses beta = mobility * Cox_areal * total_sheet_width / gate_length as a first-order estimate. The supplied example cards are uncalibrated placeholders. The charge partition remains a simple 50/50 channel split, body effect is not modelled, and the compact current equations are reduced-order approximations. The capacitance matrix is numerical and inherits those assumptions. Self-heating uses a single lumped thermal resistance. Process corner factors are illustrative placeholders, not statistical foundry corners. Verilog-A syntax and simulator behavior have not been compiled or validated.

Tests are authored but have not been executed. No compact-model calibration, SPICE correlation, TCAD correlation, silicon validation or foundry qualification is claimed.
