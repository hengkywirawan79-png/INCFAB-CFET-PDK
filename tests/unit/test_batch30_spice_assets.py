import unittest,tempfile,os
from tools.spice.compare_python_spice import compare,read_trace
from tools.spice.validate_veriloga import validate
class Batch30Tests(unittest.TestCase):
 def test_trace_compare(self):
  r=compare([(0.,0.),(.5,1e-3)],[(0.,0.),(.5,1.1e-3)])
  self.assertEqual(r["points"],2); self.assertAlmostEqual(r["max_abs_current_error_a"],1e-4)
 def test_trace_csv(self):
  with tempfile.NamedTemporaryFile("w",delete=False) as f:
   f.write("bias_v,current_a\n0,0\n0.5,0.001\n"); name=f.name
  try:self.assertEqual(len(read_trace(name)),2)
  finally:os.unlink(name)
 def test_veriloga_static_check(self):
  r=validate("models/verilog-a/incfab_cfet_unified.va")
  self.assertTrue(r["static_check_pass"]); self.assertEqual(r["qualification"],"static_text_check_only")
if __name__=="__main__":unittest.main()
