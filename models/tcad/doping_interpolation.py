"""Analytic placeholder doping profiles; concentrations are in cm^-3."""
from math import erf, sqrt

def uniform_profile(concentration_cm3):
    if concentration_cm3 < 0: raise ValueError("concentration must be non-negative")
    return lambda x,y,z: float(concentration_cm3)

def gaussian_profile(peak_cm3, center_m, sigma_m):
    if peak_cm3 < 0 or sigma_m <= 0: raise ValueError("Invalid Gaussian parameters")
    def evaluate(x,y,z):
        r2=(x-center_m[0])**2+(y-center_m[1])**2+(z-center_m[2])**2
        return peak_cm3 * __import__("math").exp(-r2/(2*sigma_m*sigma_m))
    return evaluate

def erfc_junction_profile(surface_cm3, depth_m, characteristic_length_m):
    if surface_cm3 < 0 or depth_m < 0 or characteristic_length_m <= 0:
        raise ValueError("Invalid erfc profile parameters")
    def evaluate(x,y,z):
        from math import erfc
        distance=max(0.0,abs(x)-depth_m)
        return surface_cm3*erfc(distance/characteristic_length_m)
    return evaluate
