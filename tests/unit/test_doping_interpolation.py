import pytest
from models.tcad.doping_interpolation import uniform_profile, gaussian_profile, erfc_junction_profile

def test_uniform_profile():
    f=uniform_profile(1e16)
    assert f(0,0,0)==1e16

def test_gaussian_peak_at_center():
    f=gaussian_profile(1e20,(0,0,0),1e-9)
    assert f(0,0,0)==pytest.approx(1e20)

def test_erfc_profile_decreases_with_depth():
    f=erfc_junction_profile(1e20,0,2e-9)
    assert f(5e-9,0,0)<f(0,0,0)
