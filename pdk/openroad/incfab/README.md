# INCFAB OpenROAD platform adapter

This directory provides a configuration starting point, not a complete OpenROAD
platform. The standard-cell LEF and Liberty are generated from the research JSON
metadata. The process technology LEF and extraction/RC technology files are
intentionally not supplied because no coherent, calibrated CFET process stack
has been established.

Before running place-and-route, provide and review:
- technology LEF with routing/cut layers, manufacturing grid and sites;
- validated layer/via definitions consistent with standard-cell LEF;
- RC technology files suitable for the selected OpenROAD/OpenRCX version;
- antenna, tapcell, PDN, track and pin-access rules;
- complete cell abstracts and characterized Liberty timing/power tables.

Do not point this adapter at a foundry platform unless authorized to use its
process data and files. The example values elsewhere in INCFAB remain research
placeholders.
