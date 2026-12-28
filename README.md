# INCFAB-CFET-PDK

Experimental research framework for a Complementary Field-Effect Transistor (CFET) Process Design Kit (PDK).

> **Status: Research scaffold — not a foundry-qualified PDK.**
>
> This repository is intended for device-architecture exploration, analytical modeling, compact-model development, simulation workflows, and eventual validation planning. No process flow, device model, design rule, or result should be treated as fabrication-ready or silicon-validated unless explicitly supported by measured data and documented qualification.

## Project goals

- Define a modular CFET device architecture and parameter vocabulary.
- Develop physics-informed analytical and compact models.
- Establish model interfaces for SPICE and Verilog-A.
- Plan TCAD, layout, design-rule, and validation workflows.
- Keep assumptions, equations, parameter provenance, and validation status traceable.
- Compare candidate architectures using measurable metrics rather than node labels alone.

## Research workstreams

1. **Device architecture** — stacked nFET/pFET structures, geometry, terminals, materials, and integration assumptions.
2. **Device physics** — electrostatics, transport, quantum/confinement considerations, parasitics, thermal behavior, and variability.
3. **Modeling** — analytical equations, compact-model requirements, parameter extraction, and model limitations.
4. **Simulation** — SPICE/Verilog-A and TCAD workflow definitions, testbenches, and convergence checks.
5. **Layout & rules** — conceptual layout, design-rule framework, parasitic extraction requirements, and rule traceability.
6. **Validation** — verification plans, benchmarks, uncertainty, and evidence tracking.

## Proposed repository structure

```text
INCFAB-CFET-PDK/
├── README.md
├── docs/
│   ├── architecture/
│   ├── device-physics/
│   ├── modeling/
│   ├── tcad/
│   ├── design-rules/
│   └── validation/
├── models/
│   ├── analytical/
│   ├── spice/
│   └── veriloga/
├── simulations/
│   ├── testbenches/
│   └── results/
├── layout/
├── pdk/
│   ├── technology/
│   ├── rules/
│   └── cells/
├── tests/
├── tools/
└── data/
    └── README.md
```

Directories will be introduced with their first substantive files; this tree is a proposed organization, not a claim that those artifacts already exist.

## Engineering principles

- Clearly distinguish **proposed**, **analytically estimated**, **simulated**, and **experimentally measured** results.
- Document units, assumptions, boundary conditions, parameter sources, and limitations.
- Use reproducible scripts and versioned test cases where possible.
- Avoid claiming equivalence to a commercial process node without matched, validated benchmarks.
- Treat fabrication integration, yield, reliability, and manufacturability as open research questions.

## Initial milestones

- [ ] M0 — Repository and documentation scaffold
- [ ] M1 — CFET architecture definition and parameter glossary
- [ ] M2 — Baseline analytical device model
- [ ] M3 — SPICE/Verilog-A model interface and testbench
- [ ] M4 — TCAD workflow and calibration plan
- [ ] M5 — Layout concepts and design-rule specification
- [ ] M6 — Verification and validation report

## License

License terms are to be added after the project owner selects a license.
