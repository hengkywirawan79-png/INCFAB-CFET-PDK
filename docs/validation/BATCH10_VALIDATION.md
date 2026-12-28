# Batch 10 validation

1. Validate model-card JSON syntax and schema conformance.
2. Run the dependency-free structural validator against example cards.
3. Generate all five illustrative corner variants and inspect values.
4. Verify units, terminal ordering, polarity, and geometry semantics.
5. Compare every manifest path with the repository tree.
6. Execute Python unit tests and regression runner; archive full logs.
7. Compile Verilog-A with a named simulator and archive compiler output.
8. Do not call placeholder geometry values design rules or corner factors foundry corners.

Current example cards and corner factors are intentionally illustrative and
uncalibrated. Batch completion means infrastructure files are authored, not
that these validation steps have been executed.
