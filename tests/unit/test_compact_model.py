import pytest
from models.analytical.incfab_cfet_compact import (
    CompactParams, evaluate, terminal_charges, small_signal_gm_gds
)

def test_current_is_continuous_around_threshold():
    p = CompactParams()
    a = evaluate(p, .299999, .5, -.9, -.5)["i_n_a"]
    b = evaluate(p, .300001, .5, -.9, -.5)["i_n_a"]
    assert abs(a-b) < 1e-8

def test_current_sign_tracks_drain_voltage():
    p = CompactParams()
    pos = evaluate(p, .8, .2, -.9, -.2)["i_n_a"]
    neg = evaluate(p, .8, -.2, -.9, .2)["i_n_a"]
    assert pos > 0 and neg < 0

def test_terminal_charge_conservation():
    q = terminal_charges(CompactParams(), .8, .2, -.8, -.2)
    for device in ("n", "p"):
        assert sum(q[device].values()) == pytest.approx(0.0, abs=1e-24)

def test_small_signal_returns_finite_values():
    r = small_signal_gm_gds(CompactParams(), .8, .5, -.8, -.5)
    assert r["gm_s"] > 0

def test_negative_resistance_rejected():
    with pytest.raises(ValueError):
        evaluate(CompactParams(rsource_n_ohm=-1), .8, .5, -.8, -.5)
