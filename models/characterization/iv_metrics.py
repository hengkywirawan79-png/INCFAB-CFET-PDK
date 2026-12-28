"""Numerical metrics for tabulated transistor I-V data."""
import math
def _pairs(x,y):
 if len(x)!=len(y) or len(x)<2:raise ValueError("at least two paired samples required")
 p=sorted((float(a),float(b)) for a,b in zip(x,y))
 if any(not math.isfinite(a) or not math.isfinite(b) for a,b in p):raise ValueError("finite data required")
 return p
def interpolate(x1,y1,x2,y2,x):
 if x2==x1:raise ValueError("duplicate interpolation coordinates")
 return y1+(y2-y1)*(x-x1)/(x2-x1)
def rmse(actual,predicted):
 if len(actual)!=len(predicted) or not actual:raise ValueError("paired non-empty arrays required")
 return math.sqrt(sum((float(a)-float(b))**2 for a,b in zip(actual,predicted))/len(actual))
def r_squared(actual,predicted):
 if len(actual)!=len(predicted) or not actual:raise ValueError("paired non-empty arrays required")
 mean=sum(actual)/len(actual);tot=sum((v-mean)**2 for v in actual);res=sum((a-p)**2 for a,p in zip(actual,predicted))
 return 1-res/tot if tot else None
def central_derivative(x,y,index):
 p=_pairs(x,y)
 if index<=0 or index>=len(p)-1:raise ValueError("index must have neighbors")
 return (p[index+1][1]-p[index-1][1])/(p[index+1][0]-p[index-1][0])
