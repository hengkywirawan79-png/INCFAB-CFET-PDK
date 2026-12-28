"""Uniform Cartesian finite-volume grid utilities; SI coordinates."""
import numpy as np
def make_grid_3d(x_m,y_m,z_m):
    axes=[np.asarray(v,dtype=float) for v in (x_m,y_m,z_m)]
    if any(a.ndim!=1 or len(a)<3 or np.any(np.diff(a)<=0) for a in axes):
        raise ValueError("each axis must be increasing 1-D coordinates with >=3 nodes")
    return {"x_m":axes[0],"y_m":axes[1],"z_m":axes[2],"shape":tuple(len(a) for a in axes),
      "spacing_m":tuple(float(np.diff(a)[0]) for a in axes) if all(np.allclose(np.diff(a),np.diff(a)[0]) for a in axes) else None}
def validate_uniform(grid):
    spacings=[]
    for key in ("x_m","y_m","z_m"):
        d=np.diff(grid[key])
        if not np.allclose(d,d[0]): raise ValueError("this prototype requires uniform spacing")
        spacings.append(float(d[0]))
    return tuple(spacings)
