import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "models" / "analytical"))
from incfab_cfet_reference import DeviceParameters, OperatingPoint, drain_current_a


class ReferenceModelTests(unittest.TestCase):
    def setUp(self):
        self.n = DeviceParameters("n", 1e-6, 100e-9, 0.05, 0.01, 0.4)
        self.p = DeviceParameters("p", 1e-6, 100e-9, 0.05, 0.01, 0.4)

    def test_nfet_saturation_current_positive(self):
        op = OperatingPoint(1.0, 1.0, 0.0, 0.0)
        self.assertGreater(drain_current_a(self.n, op), 0.0)

    def test_pfet_saturation_current_negative(self):
        op = OperatingPoint(0.0, 0.0, 1.0, 1.0)
        self.assertLess(drain_current_a(self.p, op), 0.0)

    def test_cutoff_current_zero(self):
        op = OperatingPoint(0.1, 0.8, 0.0, 0.0)
        self.assertEqual(drain_current_a(self.n, op), 0.0)

    def test_zero_drain_bias_current_zero(self):
        op = OperatingPoint(1.0, 0.0, 0.0, 0.0)
        self.assertEqual(drain_current_a(self.n, op), 0.0)

    def test_invalid_geometry_rejected(self):
        bad = DeviceParameters("n", 0.0, 100e-9, 0.05, 0.01, 0.4)
        with self.assertRaises(ValueError):
            drain_current_a(bad, OperatingPoint(1.0, 1.0, 0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
