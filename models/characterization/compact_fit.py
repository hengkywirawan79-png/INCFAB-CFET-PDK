"""Linear-in-parameters least-squares fitter for supplied basis functions."""
import math
def fit_linear_basis(rows,targets):
 if len(rows)!=len(targets) or not rows:raise ValueError("non-empty paired design matrix required")
 m=len(rows[0]);n=len(rows)
 if m==0 or any(len(r)!=m for r in rows) or n<m:raise ValueError("samples must be >= parameter count")
 a=[[sum(float(rows[k][i])*float(rows[k][j]) for k in range(n)) for j in range(m)]+[sum(float(rows[k][i])*float(targets[k]) for k in range(n))] for i in range(m)]
 for col in range(m):
  pivot=max(range(col,m),key=lambda r:abs(a[r][col]))
  if abs(a[pivot][col])<1e-18:raise ValueError("rank-deficient basis")
  a[col],a[pivot]=a[pivot],a[col];d=a[col][col];a[col]=[v/d for v in a[col]]
  for r in range(m):
   if r!=col:
    f=a[r][col];a[r]=[a[r][c]-f*a[col][c] for c in range(m+1)]
 coeff=[a[i][-1] for i in range(m)];pred=[sum(c*x for c,x in zip(coeff,row)) for row in rows]
 e=math.sqrt(sum((y-p)**2 for y,p in zip(targets,pred))/n)
 return {"coefficients":coeff,"rmse":e,"samples":n,"parameters":m,"method":"ordinary_least_squares_normal_equations","warning":"unregularized; inspect scaling and conditioning"}
