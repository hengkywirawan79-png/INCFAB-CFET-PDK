import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]

class Batch45TimingAssets(unittest.TestCase):
    def test_conditions_define_required_metrics(self):
        data=json.loads((ROOT/"pdk/characterization/batch45_sequential_timing_conditions.json").read_text())
        self.assertEqual(data["batch"],45)
        for key in ("clock_to_q_rise","clock_to_q_fall","setup","hold","recovery","removal"):
            self.assertIn(key,data["metrics"])

    def test_all_timing_decks_use_dffr_and_export_vectors(self):
        names=("cfet_dffr_clock_to_q.cir","cfet_dffr_setup_sweep.cir",
               "cfet_dffr_hold_sweep.cir","cfet_dffr_recovery_removal.cir")
        for name in names:
            source=(ROOT/"tests/spice"/name).read_text()
            self.assertIn("INCFAB_DFFR",source)
            self.assertIn("wrdata results/batch45/",source)
            self.assertIn("set wr_singlescale",source)

    def test_analyzer_documents_surrogate_limit(self):
        source=(ROOT/"tools/characterization/analyze_sequential_timing.py").read_text()
        self.assertIn("does not infer pass/fail limits",source)
        self.assertIn("clock-to-q-rise","".join(source.split()))

if __name__=="__main__":
    unittest.main()
