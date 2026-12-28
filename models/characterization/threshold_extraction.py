"""Constant-current threshold extraction."""
from models.characterization.iv_metrics import _pairs,interpolate
def constant_current_vth(vgs,id_values,target_current_a):
 if target_current_a<=0:raise ValueError("target current must be positive")
 p=_pairs(vgs,[abs(float(v)) for v in id_values])
 for (x1,y1),(x2,y2) in zip(p,p[1:]):
  if y1==target_current_a:return {"vth_v":x1,"method":"constant_current","target_current_a":target_current_a}
  if (y1-target_current_a)*(y2-target_current_a)<=0:return {"vth_v":interpolate(y1,x1,y2,x2,target_current_a),"method":"constant_current","target_current_a":target_current_a}
 raise ValueError("target current outside curve range")
