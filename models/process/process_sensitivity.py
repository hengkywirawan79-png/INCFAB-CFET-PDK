"""Finite-difference local sensitivity for user-supplied scalar response functions."""
def local_sensitivity(response,parameters,steps):
 base=response(dict(parameters));out={}
 for key,value in parameters.items():
  h=steps.get(key)
  if h is None or h<=0:raise ValueError("positive finite-difference step required for "+key)
  plus=dict(parameters);minus=dict(parameters);plus[key]=value+h;minus[key]=value-h
  rp=response(plus);rm=response(minus);derivative=(rp-rm)/(2*h)
  out[key]={"derivative":derivative,"step":h,"normalized":derivative*value/base if base!=0 else None}
 return {"baseline_response":base,"sensitivities":out,"method":"central_finite_difference_local_only"}
