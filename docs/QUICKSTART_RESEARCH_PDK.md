# Quickstart — INCFAB CFET research PDK

## Requirements

Python 3.10+ is the suggested baseline for the standard-library utilities. Some analytical modules may require NumPy or other dependencies; consult each module and install only its documented requirements. No dependency lockfile is asserted by this quickstart.

## Clone and inspect

```bash
git clone https://github.com/hengkywirawan79-png/INCFAB-CFET-PDK.git
cd INCFAB-CFET-PDK
python --version
```

## Validate configuration

```bash
python tools/pdk/pdk_cli.py validate --root .
```

## Run unit tests

```bash
python -m unittest discover -s tests/unit -v
python -m unittest discover -s tests/integration -v
```

Some test groups may require optional packages or additional simulator tooling. Record actual outcomes; a test source file is not evidence of a passing test.

## Inspect release inventory

```bash
python tools/pdk/build_release_manifest.py --root . --output pdk/release/release_inventory.json
```

## Engineering caution

The repository is an experimental research framework. Do not use its current geometry, layer numbers, model coefficients, or design-rule placeholders for fabrication or signoff. SPICE and Verilog-A assets require simulator-specific validation.
