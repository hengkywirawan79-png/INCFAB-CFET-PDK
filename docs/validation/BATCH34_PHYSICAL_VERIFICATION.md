# Batch 34 — Physical verification and extraction screens

## Deliverables

- A versioned, explicitly illustrative verification profile.
- N/P bounding-box center-offset screen.
- 2-D contact/via enclosure checks.
- 3-D axis-aligned inter-tier clearance screen.
- Parallel-plate capacitance estimator.
- GDSII record-framing CLI and combined regression report.
- Unit tests for the pure-Python checks.

## Interpretation

These tools are early research screens, not foundry DRC or LVS. Overlay is represented by the displacement between supplied bounding-box centers; this is not a process overlay model. Enclosure checks operate on axis-aligned rectangles. Inter-tier clearance uses box geometry and cannot model conformal dielectric surfaces, corner fields, defects, or breakdown. The capacitance estimator omits fringing, quantum, frequency, and 3-D field effects.

The GDSII inspector checks record framing and a limited set of expected record types. It is not a complete GDSII parser or proof that a file opens in an EDA tool. The report aggregator only combines results supplied to it; it does not run the checks itself.

## Validation status

Tests are authored but have not been executed in this commit. No simulator, field solver, KLayout, Magic, Netgen, Calibre, Pegasus, TCAD, or foundry rule deck was run. No parasitic extraction, TCAD correlation, silicon validation, or process qualification is claimed.

## Required next steps

1. Define an authoritative coordinate and polygon schema shared by all layout tools.
2. Add polygon Boolean operations and true 3-D solid intersections.
3. Integrate a supported GDSII/OASIS parser and independent viewer.
4. Replace illustrative limits with measured process capability and foundry rules.
5. Implement net-aware extraction and LVS against schematic connectivity.
6. Correlate capacitance estimates with a calibrated field solver.
