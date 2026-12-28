import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "models" / "analytical"))
from incfab_cfet_advanced import (
    AdvancedParameters, drain_current_a, effective_threshold,
    effective_mobility, first_order_gate_capacitance,
    self_heated_temperature_k, subthreshold_current,
)


class AdvancedEffectsTests(unittest.TestCase):
    def setUp(self):
        self.p = AdvancedParameters(
            polarity="n", width_m=1e-6, length_m=100e-9,
            mobility_m2_vs=0.05, cox_f_m2=0.01, vth0_v=0.4,
            subthreshold_swing_v_dec=0.09, dibl_v_per_v=0.03,
            channel_length_modulation_per_v=0.05, vsat_m_s=1e5,
            mobility_degradation_per_v=0.2,
        )

    def test_dibl_reduces_threshold(self):
        self.assertLess(effective_threshold(0.4, 0.05, 1.0), 0.4)

    def test_mobility_degrades_with_overdrive(self):
        self.assertLess(effective_mobility(0.05, 0.2, 1.0), 0.05)

    def test_subthreshold_current_positive(self):
        self.assertGreater(subthreshold_current(self.p, 0.2, 0.5, 0.4), 0.0)

    def test_strong_inversion_current_positive(self):
        self.assertGreater(drain_current_a(self.p, 1.0, 1.0, 0.0), 0.0)

    def test_polarity_signed_current(self):
        pp = AdvancedParameters(**{**self.p.__dict__, "polarity": "p"})
        self.assertLess(drain_current_a(pp, 0.0, 0.0, 1.0), 0.0)

    def test_gate_capacitance_area_estimate(self):
        self.assertAlmostEqual(first_order_gate_capacitance(self.p), 1e-15)

    def test_thermal_rise(self):
        self.assertAlmostEqual(self_heated_temperature_k(300.0, 0.01, 100.0), 301.0)


if __name__ == "__main__":
    unittest.main()
