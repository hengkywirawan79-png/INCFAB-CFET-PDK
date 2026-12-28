"""Combine independent failure probabilities for a simple reliability screen."""
from models.reliability.dielectric_tddb import weibull_failure_probability
def series_system_survival(survival_probabilities):
 if not survival_probabilities:raise ValueError("at least one component required")
 result=1.0
 for p in survival_probabilities:
  if not 0<=p<=1:raise ValueError("survival probabilities must be within [0,1]")
  result*=p
 return result
def reliability_summary(tddb_probability=None,other_failure_probabilities=None):
 probs=[] if other_failure_probabilities is None else list(other_failure_probabilities)
 if tddb_probability is not None:probs.append(tddb_probability)
 if any(not 0<=p<=1 for p in probs):raise ValueError("failure probabilities must be within [0,1]")
 survival=series_system_survival([1-p for p in probs]) if probs else 1.0
 return {"combined_failure_probability":1-survival,"combined_survival_probability":survival,"assumption":"independent competing failure mechanisms; illustrative only"}
