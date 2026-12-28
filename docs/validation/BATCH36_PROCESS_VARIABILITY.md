# Batch 36 — CFET process variability and yield research

## Added capabilities

- Synthetic process parameter catalog for N/P sheet thickness, gate length, spacer, inter-tier dielectric, contact resistance, threshold voltage and overlay.
- Reproducible normal, positive-truncated normal and lognormal sampling.
- Distribution summaries, percentile estimates and a simple Cpk calculation.
- Rule-based hard-limit Monte Carlo yield screening.
- Local central finite-difference sensitivity for arbitrary scalar response functions.
- Qualitative process risk register.

## Important interpretation

The parameter catalog contains synthetic software-test values, not measured process distributions, design targets or foundry capability. The first study script draws parameters independently; correlations require a separately specified covariance model. The yield screen is only as meaningful as its input limits and does not predict real wafer yield. Cpk assumes a stable, approximately normal process and is not a capability claim here. Local finite differences do not replace global sensitivity analysis or device simulation.

## Validation status

Tests are authored but not executed. No Monte Carlo run, statistical verification, TCAD/device simulation, wafer data analysis, or silicon correlation is claimed. No manufacturing yield figure should be inferred from this package.

## Next work

Introduce validated parameter covariance, device-response coupling, sensitivity ranking, confidence intervals, wafer/lot hierarchy and measured-data ingestion. Then compare simulated distributions against actual process metrology and electrical characterization.
