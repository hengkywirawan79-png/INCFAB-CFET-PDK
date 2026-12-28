"""Distribution summaries and empirical quantiles without external dependencies."""
import math

def summarize(values):
 x=sorted(float(v) for v in values)
 if not x:raise ValueError("values cannot be empty")
 mean=sum(x)/len(x);var=sum((v-mean)**2 for v in x)/(len(x)-1) if len(x)>1 else 0.0
 def q(p):
  pos=(len(x)-1)*p;lo=int(math.floor(pos));hi=int(math.ceil(pos));return x[lo]+(x[hi]-x[lo])*(pos-lo)
 return {"count":len(x),"mean":mean,"sigma":math.sqrt(var),"min":x[0],"p01":q(.01),"p50":q(.5),"p99":q(.99),"max":x[-1]}
def cpk(values,lower=None,upper=None):
 s=summarize(values);sig=s["sigma"]
 if sig==0:return {"cpk":None,"reason":"zero_sample_sigma"}
 vals=[]
 if lower is not None:vals.append((s["mean"]-lower)/(3*sig))
 if upper is not None:vals.append((upper-s["mean"])/(3*sig))
 if not vals:raise ValueError("at least one specification limit is required")
 return {"cpk":min(vals),"assumption":"normal_process_approximation_not_capability_claim"}
