import unittest
import numpy as np
from models.tcad.sparse_jacobian_3d import sparse_finite_difference_jacobian
from models.tcad.newton_sparse_3d import solve_sparse_newton
from models.tcad.residual_scaling_3d import scale_residual_blocks,scale_state_blocks
from models.tcad.np_shared_electrostatics import solve_np_shared_electrostatics
from models.tcad.bias_continuation import run_bias_continuation
from models.tcad.solver_benchmark_3d import diode_like_residual,diode_like_solution_reference
class Batch28Tests(unittest.TestCase):
 def test_sparse_jacobian(self):
  f=lambda x:np.array([2*x[0]+x[1],x[1]**2])
  J=sparse_finite_difference_jacobian(f,np.array([1.,2.]))
  self.assertTrue(np.allclose(J.toarray(),[[2,1],[0,4]],atol=1e-5))
 def test_sparse_newton(self):
  x,info=solve_sparse_newton(diode_like_residual,np.array([1.5,1.5]),tolerance=1e-9)
  self.assertTrue(info["converged"]); self.assertTrue(np.allclose(x,diode_like_solution_reference(),atol=1e-7))
 def test_positive_bound(self):
  f=lambda x:np.array([x[0]+1])
  x,info=solve_sparse_newton(f,np.array([1.]),positive_indices=(0,),max_iterations=3)
  self.assertFalse(info["converged"]); self.assertGreaterEqual(x[0],0)
 def test_scaling(self):
  r=scale_residual_blocks([2],[4],[6],(2,2,3)); self.assertTrue(np.allclose(r,[1,2,2]))
  s=scale_state_blocks(np.ones((2,)),np.ones(2)*4,np.ones(2)*8,2,4); self.assertEqual(s.size,6)
 def test_np_coupling(self):
  f=lambda vg,vd,q:{"surface_potential_v":vg+0.01*q,"current_a":vd}
  r=solve_np_shared_electrostatics(f,f,1,1,1,1,1e-15)
  self.assertTrue(r["converged"])
 def test_continuation(self):
  def solve(v,guess): return {"converged":True,"solution":v*v}
  points,info=run_bias_continuation(solve,0,1,0.2,0.01,0.4)
  self.assertTrue(info["reached_target"]); self.assertAlmostEqual(points[-1]["bias_v"],1)
if __name__=="__main__": unittest.main()
