"""Lumped thermal screening for a CFET stack."""
def junction_temperature(power_w,ambient_k,thermal_resistance_k_w):
 if power_w<0 or ambient_k<=0 or thermal_resistance_k_w<0:raise ValueError("invalid thermal inputs")
 return ambient_k+power_w*thermal_resistance_k_w
def two_tier_temperature(power_n_w,power_p_w,ambient_k,rnn,rpp,rnp):
 if min(power_n_w,power_p_w)<0 or min(rnn,rpp,rnp)<0 or ambient_k<=0:raise ValueError("invalid thermal network")
 tn=ambient_k+rnn*power_n_w+rnp*power_p_w
 tp=ambient_k+rnp*power_n_w+rpp*power_p_w
 return {"n_tier_temperature_k":tn,"p_tier_temperature_k":tp,"temperature_difference_k":tn-tp,"method":"symmetric_cross_coupled_lumped_rc"}
