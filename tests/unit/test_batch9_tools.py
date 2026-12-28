import pytest
from models.analytical.incfab_cfet_charge_tools import (
    project_conservative_matrix, conservation_residuals, displacement_currents
)
from models.analytical.incfab_cfet_extraction import fit_scale, fit_affine

def test_projection_enforces_row_and_column_sums():
    m = project_conservative_matrix([[2.,-1.,0.],[-1.,2.,-1.],[0.,-1.,2.]])
    r = conservation_residuals(m)
    assert r["max_row_sum_abs"] < 1e-12
    assert r["max_column_sum_abs"] < 1e-12

def test_displacement_current_dimensions():
    m = [[1.,-1.],[-1.,1.]]
    assert displacement_currents(m,[1.,0.]) == [1.,-1.]

def test_fit_scale():
    r = fit_scale([1,2,3],[2,4,6])
    assert r["scale"] == pytest.approx(2)
    assert r["rmse"] == pytest.approx(0)

def test_fit_affine():
    r = fit_affine([1,2,3],[3,5,7])
    assert r["slope"] == pytest.approx(2)
    assert r["intercept"] == pytest.approx(1)
