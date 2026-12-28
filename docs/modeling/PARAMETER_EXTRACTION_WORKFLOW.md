# Parameter extraction workflow

1. Define device geometry, polarity, bias range, and temperature range.
2. Acquire measured or TCAD reference data with provenance.
3. Separate training and holdout points.
4. Fit only parameters identifiable from the selected experiment.
5. Report parameter bounds, covariance, residuals, and fit-domain limits.
6. Validate on holdout data and additional geometries.
7. Store source data, scripts, tool versions, and commit SHA in the evidence ledger.

The included helpers support simple one-parameter and affine fits only. They do
not provide robust nonlinear compact-model extraction or uncertainty analysis.
