# INCFAB CFET Standard Cell Library — Batch 1

## Objective

Define a consistent architecture and release contract for a CFET-oriented standard-cell library. The initial target is a logical cell library implemented with the repository's complementary stacked N/P research device concept.

## Library organization

The planned families are basic logic, compound logic, muxes, sequential elements, arithmetic, clock, physical-only and power/isolation cells. Each cell may have multiple drive strengths, but a drive suffix is permitted only after a distinct implementation and characterization exist.

## Required views

Every released cell is expected to have functional Verilog, transistor-level SPICE/CDL, Liberty timing/power, LEF physical abstract, GDSII layout, schematic intent, characterization data and verification evidence. Views must agree on cell names, pins, polarity, power pins and physical dimensions.

## CFET-specific concerns

The stacked N/P topology introduces vertical terminal access, inter-tier isolation, gate/contact routing, local interconnect, thermal and parasitic constraints. A logical complementary inverter is not sufficient evidence that a manufacturable cell layout exists. Device topology and pin access must be resolved before generalizing the cell architecture.

## Current scope

This batch creates architecture and specification artifacts only. It does not generate a complete standard-cell library, calibrated Liberty tables, production LEF/GDSII, or DRC/LVS signoff. The existing inverter remains a schematic-level research example.

## Next implementation steps

Define the transistor and routing topology, implement the INV reference views, then expand to BUF/NAND/NOR and compound logic. Sequential cells and clock/power cells follow only after the device models and characterization flow are sufficiently stable.
