# OpenROAD-flow-scripts design configuration (scaffold).
export DESIGN_NAME = incfab_inverter
export PLATFORM = incfab
export VERILOG_FILES = $(DESIGN_HOME)/$(DESIGN_NICKNAME)/src/$(DESIGN_NAME).v
export SDC_FILE = $(DESIGN_HOME)/$(DESIGN_NICKNAME)/constraint.sdc
export CORE_UTILIZATION = 35
export PLACE_DENSITY = 0.45
export CLOCK_PERIOD = 1.0
export DIE_AREA = 0 0 10 10
export CORE_AREA = 1 1 9 9
