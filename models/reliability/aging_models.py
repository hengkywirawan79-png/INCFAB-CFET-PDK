"""Screening-level BTI and HCI aging laws; coefficients must be fitted to data."""
import math
KB_EV=8.617333262e-5
def _positive(**kw):
 for k,v in kw.items():
  if not math.isfinite(float(v)) or float(v)<0:raise ValueError(k+" must be finite and nonnegative")
def bti_threshold_shift(time_s,temp_k,amplitude_v_s_n,exponent,activation_energy_ev,voltage_factor=1.0):
 _positive(time_s=time_s,temp_k=temp_k,amplitude=amplitude_v_s_n,exponent=exponent,activation_energy=activation_energy_ev,voltage_factor=voltage_factor)
 if temp_k<=0:raise ValueError("temperature must be positive")
 return amplitude_v_s_n*(time_s**exponent)*math.exp(-activation_energy_ev/(KB_EV*temp_k))*voltage_factor
def hci_damage(time_s,temp_k,amplitude_s_n,exponent,activation_energy_ev,field_factor=1.0):
 _positive(time_s=time_s,temp_k=temp_k,amplitude=amplitude_s_n,exponent=exponent,activation_energy=activation_energy_ev,field_factor=field_factor)
 if temp_k<=0:raise ValueError("temperature must be positive")
 return amplitude_s_n*(time_s**exponent)*math.exp(-activation_energy_ev/(KB_EV*temp_k))*field_factor
def apply_threshold_aging(vth_initial_v,delta_vth_v,polarity="n"):
 if polarity not in ("n","p"):raise ValueError("polarity must be n or p")
 return vth_initial_v+(delta_vth_v if polarity=="n" else -abs(delta_vth_v))
