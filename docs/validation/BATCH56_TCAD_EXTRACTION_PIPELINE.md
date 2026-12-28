# Batch 56 — CFET TCAD / Measurement Extraction Pipeline

## Deliverables
- Dataset structure and provenance auditor.
- Descriptive transfer-curve metric extractor.
- N/P sweep protocol and measurement controls.
- Unit-test fixtures and manifest.

## Audit
```bash
python tools/models/audit_extraction_dataset.py tests/fixtures/batch56_empty_dataset.csv --output build/models/batch56_audit.json
```
The included empty fixture is intentionally invalid as a calibration dataset.

## Descriptive metrics
```bash
python tools/models/extract_transfer_metrics.py path/to/your_dataset.csv --output build/models/batch56_transfer_metrics.json
```
Run only after supplying a complete dataset with all provenance columns. The extractor reports point counts, maximum absolute current and finite-difference transconductance. It does not extract threshold voltage or subthreshold slope and does not fit model parameters.

## Validation
```bash
python -m unittest tests.unit.test_batch56_extraction_pipeline -v
```

## Scientific status
No TCAD or laboratory measurements are included. No parameter fitting or calibration has been performed. The dataset protocol requires provenance and uncertainty. Keep raw source datasets immutable and reserve held-out devices/runs for validation. A structurally valid CSV is not evidence that its contents are physically correct.
