"""Local gm/gds estimates on rectangular I-V grids."""
def gm_gds_at_bias(vgs_values,vds_values,id_grid,gate_index,drain_index):
 if len(id_grid)!=len(vgs_values) or any(len(row)!=len(vds_values) for row in id_grid):raise ValueError("Id grid shape mismatch")
 if not 0<gate_index<len(vgs_values)-1 or not 0<drain_index<len(vds_values)-1:raise ValueError("central neighbors required")
 gm=(id_grid[gate_index+1][drain_index]-id_grid[gate_index-1][drain_index])/(vgs_values[gate_index+1]-vgs_values[gate_index-1])
 gds=(id_grid[gate_index][drain_index+1]-id_grid[gate_index][drain_index-1])/(vds_values[drain_index+1]-vds_values[drain_index-1])
 return {"gm_s":gm,"gds_s":gds,"bias_vgs_v":vgs_values[gate_index],"bias_vds_v":vds_values[drain_index],"method":"central_finite_difference"}
