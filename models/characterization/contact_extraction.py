"""Resistance and contact-chain extraction helpers."""
from math import sqrt
def resistance_from_iv(voltage_v,current_a):
 if len(voltage_v)!=len(current_a) or len(current_a)<2 or any(i==0 for i in current_a):raise ValueError("paired nonzero-current data required")
 ratios=[v/i for v,i in zip(voltage_v,current_a)]
 return {"mean_resistance_ohm":sum(ratios)/len(ratios),"samples":len(ratios),"method":"mean_pointwise_V_over_I"}
def contact_chain_fit(contact_count,resistance_ohm):
 if len(contact_count)!=len(resistance_ohm) or len(contact_count)<2:raise ValueError("paired chain data required")
 n=len(contact_count);mx=sum(contact_count)/n;my=sum(resistance_ohm)/n;den=sum((x-mx)**2 for x in contact_count)
 if den==0:raise ValueError("contact counts must vary")
 slope=sum((x-mx)*(y-my) for x,y in zip(contact_count,resistance_ohm))/den;intercept=my-slope*mx
 e=sqrt(sum((slope*x+intercept-y)**2 for x,y in zip(contact_count,resistance_ohm))/n)
 return {"resistance_per_contact_ohm":slope,"series_intercept_ohm":intercept,"rmse_ohm":e,"samples":n,"assumption":"linear_chain_model; de-embedding required"}
