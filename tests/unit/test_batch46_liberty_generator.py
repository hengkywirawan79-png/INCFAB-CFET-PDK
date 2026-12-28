import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "generate_liberty", ROOT / "tools/liberty/generate_liberty.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

class LibertyGeneratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "pdk/liberty/incfab_research_library.json").read_text())

    def test_library_header_and_units(self):
        out = mod.generate(self.data)
        self.assertIn('library ("INCFAB_CFET_RESEARCH")', out)
        self.assertIn('time_unit : "1ns";', out)

    def test_combinational_function_and_timing_arc(self):
        out = mod.generate(self.data)
        self.assertIn('function : "!A";', out)
        self.assertIn('timing_type : "combinational";', out)

    def test_sequential_ff_group(self):
        out = mod.generate(self.data)
        self.assertIn('ff ("IQ", "CLK")', out)

    def test_no_fake_characterization_tables(self):
        out = mod.generate(self.data)
        self.assertNotIn("cell_rise (", out)
        self.assertNotIn("cell_fall (", out)

if __name__ == "__main__":
    unittest.main()
