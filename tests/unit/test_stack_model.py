import pytest
from models.analytical.incfab_cfet_stack import (
    StackGeometry, StackBias, StackParameters,
    interlayer_capacitance_f, evaluate_stack,
)

@pytest.fixture
def geometry():
    return StackGeometry(20e-9, 30e-9, 8e-9, 8e-9, 10e-9, 3.9, 1e-14)

@pytest.fixture
def params():
    return StackParameters(0.3, 0.3, 1e-3, 1e-3,
                           coupling_n_from_p=0.02,
                           coupling_p_from_n=0.02)

def test_capacitance_positive(geometry):
    assert interlayer_capacitance_f(geometry) > 0

def test_capacitance_decreases_with_gap(geometry):
    c1 = interlayer_capacitance_f(geometry)
    wider_gap = StackGeometry(geometry.lch_m, geometry.width_m,
        geometry.n_thickness_m, geometry.p_thickness_m,
        2 * geometry.interlayer_gap_m, geometry.dielectric_k,
        geometry.overlap_area_m2)
    assert interlayer_capacitance_f(wider_gap) == pytest.approx(c1 / 2)

def test_invalid_geometry_rejected():
    bad = StackGeometry(0, 30e-9, 8e-9, 8e-9, 10e-9)
    with pytest.raises(ValueError):
        interlayer_capacitance_f(bad)

def test_temperature_rises_with_power(geometry, params):
    bias = StackBias(0.9, 0.7, -0.9, -0.7, 300)
    result = evaluate_stack(geometry, bias, params)
    assert result["power_w"] >= 0
    assert result["estimated_junction_temperature_k"] >= 300

def test_invalid_coupling_rejected():
    bad = StackParameters(.3, .3, 1e-3, 1e-3, coupling_n_from_p=1.2)
    with pytest.raises(ValueError):
        bad.validate()
