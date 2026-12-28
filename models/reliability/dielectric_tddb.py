"""Weibull TDDB probability and quantile calculations."""
import math
def weibull_failure_probability(time_s,eta_s,beta):
 if time_s<0 or eta_s<=0 or beta<=0:raise ValueError("invalid Weibull parameters")
 return -math.expm1(-((time_s/eta_s)**beta))
def weibull_quantile(probability,eta_s,beta):
 if not 0<probability<1 or eta_s<=0 or beta<=0:raise ValueError("invalid Weibull parameters")
 return eta_s*(-math.log1p(-probability))**(1/beta)
def weibull_survival(time_s,eta_s,beta):return 1-weibull_failure_probability(time_s,eta_s,beta)
