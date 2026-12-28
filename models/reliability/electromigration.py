"""Black-equation electromigration lifetime screening."""
import math
KB_EV=8.617333262e-5
def black_mttf_seconds(current_density_a_m2,temp_k,prefactor,n_exponent,activation_energy_ev):
 if current_density_a_m2<=0 or temp_k<=0 or prefactor<=0 or n_exponent<=0 or activation_energy_ev<0:raise ValueError("invalid Black-equation inputs")
 return prefactor*(current_density_a_m2**(-n_exponent))*math.exp(activation_energy_ev/(KB_EV*temp_k))
def current_density(current_a,area_m2):
 if area_m2<=0:raise ValueError("area must be positive")
 return abs(current_a)/area_m2
