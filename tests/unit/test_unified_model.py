import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "models" / "analytical"))
from incfab_cfet_unified import (
    UnifiedParameters, drain_current_a, terminal_charges_c,
    small_signal_gm_gds, self_consistent_temperature_k,
)


class UnifiedModelTests(unittest.TestCase):
    def setUp(self):
        self.p = UnifiedParameters(
            polarity="n", width_m=1e-6, length_m=100e-9,
            mobility_m2_vs=0.05, cox_f_m2=0.01, threshold_v=0.4,
        )

    def test_current_continuous_near_threshold(self):
        low = drain_current_a(self.p, 0.399999, 0.8, 0.0)
        high = drain_current_a(self.p, 0.400001, 0.8, 0.0)
        self.assertLess(abs(high - low), 1e-8)

    def test_current_positive_for_nfet(self):
        self.assertGreater(drain_current_a(self.p, 1.0, 1.0, 0.0), 0.0)

    def test_pfet_current_negative(self):
        pp = UnifiedParameters(**{**self.p.__dict__, "polarity": "p"})
        self.assertLess(drain_current_a(pp, 0.0, 0.0, 1.0), 0.0)

    def test_terminal_charge_conservation(self):
        q = terminal_charges_c(self.p, 0.8, 0.8, 0.0)
        self.assertAlmostEqual(sum(q.values()), 0.0, places=24)

    def test_small_signal_derivatives_finite(self):
        result = small_signal_gm_gds(self.p, 0.8, 0.8, 0.0)
        self.assertTrue(abs(result["gm_s"]) < float("inf"))
        self.assertTrue(abs(result["gds_s"]) < float("inf"))

    def test_thermal_iteration_no_resistance(self):
        self.assertEqual(self_consistent_temperature_k(self.p, 0.8, 0.8, 0.0), 300.0)

    def test_invalid_parameters_rejected(self):
        bad = UnifiedParameters(**{**self.p.__dict__, "width_m": -1.0})
        with self.assertRaises(ValueError):
            drain_current_a(bad, 1.0, 1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
