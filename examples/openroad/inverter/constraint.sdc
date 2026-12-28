# Illustrative constraints only; not a timing target.
create_clock -name virtual_clk -period 1.0
set_input_delay 0.10 -clock virtual_clk [get_ports a]
set_output_delay 0.10 -clock virtual_clk [get_ports y]
set_load 0.002 [get_ports y]
