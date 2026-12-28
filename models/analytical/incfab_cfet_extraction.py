"""Simple least-squares extraction helpers for one-parameter linear fits."""
from math import sqrt

def fit_scale(x_values, y_values):
    """Fit y ~= a*x through origin; return scale and RMSE."""
    if len(x_values) != len(y_values) or not x_values:
        raise ValueError("Input arrays must be non-empty and equal length")
    denom = sum(x*x for x in x_values)
    if denom == 0:
        raise ValueError("At least one x value must be non-zero")
    scale = sum(x*y for x, y in zip(x_values, y_values))/denom
    rmse = sqrt(sum((scale*x-y)**2 for x, y in zip(x_values, y_values))/len(x_values))
    return {"scale": scale, "rmse": rmse, "samples": len(x_values)}

def fit_affine(x_values, y_values):
    """Fit y ~= slope*x + intercept using ordinary least squares."""
    if len(x_values) != len(y_values) or len(x_values) < 2:
        raise ValueError("At least two paired samples are required")
    n = len(x_values)
    mx, my = sum(x_values)/n, sum(y_values)/n
    sxx = sum((x-mx)**2 for x in x_values)
    if sxx == 0:
        raise ValueError("x values must not all be identical")
    slope = sum((x-mx)*(y-my) for x, y in zip(x_values,y_values))/sxx
    intercept = my-slope*mx
    rmse = sqrt(sum((slope*x+intercept-y)**2 for x,y in zip(x_values,y_values))/n)
    return {"slope": slope, "intercept": intercept, "rmse": rmse, "samples": n}
