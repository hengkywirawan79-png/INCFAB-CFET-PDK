"""Subthreshold swing and DIBL extraction."""
import math
from models.characterization.iv_metrics import _pairs
def subthreshold_swing(vgs,id_values,minimum_a,maximum_a):
 if minimum_a<=0 or maximum_a<=minimum_a:raise ValueError("invalid current window")
 pts=[(v,math.log10(abs(i))) for v,i in _pairs(vgs,id_values) if minimum_a<=abs(i)<=maximum_a]
 if len(pts)<2:raise ValueError("insufficient points in selected window")
 mx=sum(x for x,y in pts)/len(pts);my=sum(y for x,y in pts)/len(pts);den=sum((x-mx)**2 for x,y in pts)
 if den==0:raise ValueError("zero gate voltage span")
 slope=sum((x-mx)*(y-my) for x,y in pts)/den
 if slope<=0:raise ValueError("current must increase with gate voltage")
 return {"ss_mV_dec":1000/slope,"fit_points":len(pts),"current_window_a":[minimum_a,maximum_a]}
def dibl(vth_low_v,vth_high_v,vds_low_v,vds_high_v):
 delta=vds_high_v-vds_low_v
 if delta==0:raise ValueError("drain voltage difference must be nonzero")
 return {"dibl_mV_V":1000*(vth_low_v-vth_high_v)/delta,"delta_vds_v":delta}
