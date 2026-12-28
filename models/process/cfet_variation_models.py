"""Small reusable statistical distributions for CFET process studies."""
import math, random

def normal(rng,mean,sigma):
 if sigma<0: raise ValueError("sigma must be nonnegative")
 return rng.gauss(mean,sigma)
def truncated_normal_positive(rng,mean,sigma,lower=0.0,max_attempts=10000):
 if mean<=lower or sigma<0: raise ValueError("invalid truncated-normal parameters")
 if sigma==0:return mean
 for _ in range(max_attempts):
  x=rng.gauss(mean,sigma)
  if x>lower:return x
 raise RuntimeError("unable to draw positive truncated-normal sample")
def lognormal_from_median(rng,median,geometric_sigma):
 if median<=0 or geometric_sigma<1: raise ValueError("median must be positive and geometric_sigma >= 1")
 return rng.lognormvariate(math.log(median),math.log(geometric_sigma))
def sample_catalog(catalog,count=1000,seed=1):
 if count<1:raise ValueError("count must be positive")
 rng=random.Random(seed);out={p["id"]:[] for p in catalog["parameters"]}
 for _ in range(count):
  for p in catalog["parameters"]:
   d=p["distribution"];m=float(p["nominal"]);s=float(p.get("sigma",0))
   if d=="normal":v=normal(rng,m,s)
   elif d=="normal_truncated_positive":v=truncated_normal_positive(rng,m,s,float(p.get("lower",0)))
   elif d=="lognormal":v=lognormal_from_median(rng,m,float(p["geometric_sigma"]))
   else:raise ValueError("unsupported distribution: "+d)
   out[p["id"]].append(v)
 return {"samples":out,"count":count,"seed":seed,"status":"synthetic_parameter_sampling"}
