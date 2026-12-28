"""Rule-based Monte Carlo yield screen for illustrative CFET geometry limits."""
import math

def evaluate_sample(sample,limits):
 failures=[]
 for key,lim in limits.items():
  if key not in sample:continue
  value=sample[key]
  if "min" in lim and value<lim["min"]:failures.append(key+"_below_min")
  if "max" in lim and value>lim["max"]:failures.append(key+"_above_max")
 if "overlay_x" in sample and "overlay_y" in sample and "overlay_radial_max" in limits:
  if math.hypot(sample["overlay_x"],sample["overlay_y"])>limits["overlay_radial_max"]["max"]:failures.append("overlay_radial_above_max")
 return {"passed":not failures,"failure_modes":failures}
def estimate_screen(samples,limits):
 if not samples:raise ValueError("samples required")
 outcomes=[evaluate_sample(s,limits) for s in samples]
 passed=sum(o["passed"] for o in outcomes)
 counts={}
 for o in outcomes:
  for f in o["failure_modes"]:counts[f]=counts.get(f,0)+1
 return {"sample_count":len(samples),"pass_count":passed,"fail_count":len(samples)-passed,"empirical_yield":passed/len(samples),"failure_mode_counts":counts,"status":"assumption_driven_monte_carlo_screen_not_fab_yield"}
