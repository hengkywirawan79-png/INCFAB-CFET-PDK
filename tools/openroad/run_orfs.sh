#!/usr/bin/env bash
# Convenience launcher. Requires a separately installed OpenROAD-flow-scripts checkout.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
: "${OPENROAD_FLOW_HOME:?Set OPENROAD_FLOW_HOME to your OpenROAD-flow-scripts checkout}"
python3 "$ROOT/tools/openroad/prepare_platform.py"
echo "Generated LEF/Liberty research artifacts under $ROOT/build/openroad/incfab"
echo "STOP: the INCFAB platform is incomplete until process technology LEF and RC rules are supplied."
echo "This script deliberately does not launch place-and-route with placeholder technology data."
