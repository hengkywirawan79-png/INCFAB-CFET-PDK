"""N/P tier mismatch metrics; sign convention is N minus P."""
def compare_tiers(n_metrics,p_metrics,keys=("vth_v","ss_mV_dec","gm_s","gds_s")):
 out={}
 for key in keys:
  if key in n_metrics and key in p_metrics:
   n=float(n_metrics[key]);p=float(p_metrics[key]);den=(abs(n)+abs(p))/2
   out[key]={"n_minus_p":n-p,"relative_mismatch_fraction":(n-p)/den if den else None}
 return {"metrics":out,"warning":"match geometry, temperature, bias and current conventions"}
