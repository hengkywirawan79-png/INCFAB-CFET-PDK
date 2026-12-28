# INCFAB OpenROAD platform adapter — research scaffold.
# Supply process-qualified technology files before attempting implementation.
export PLATFORM_DIR ?= $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
export TECH_LEF ?= $(PLATFORM_DIR)/tech/INCFAB_TECH_PLACEHOLDER.lef
export SC_LEF ?= $(PLATFORM_DIR)/lef/INCFAB_SC.lef
export LIB_FILES ?= $(PLATFORM_DIR)/lib/INCFAB_SC.lib
export DONT_USE_CELLS ?=
# These files are intentionally not fabricated by this repository yet:
# technology LEF, RC extraction rules, layer map, antenna rules and site rules.
