import unittest
import numpy as np
from models.tcad.grid_3d import make_grid_3d
from models.tcad.poisson_3d_sparse import assemble_poisson_3d_sparse,solve_poisson_3d_sparse
from models.tcad.continuity_3d import flux_divergence_3d,continuity_residual_3d
from models.tcad.recombination import srh_recombination,radiative_recombination,auger_recombination
from models.tcad.coupled_residual_3d import assemble_residual_3d,pack_state_3d,unpack_state_3d
from models.tcad.jacobian_3d import finite_difference_jacobian
from models.tcad.gummel_3d import solve_gummel_3d
from models.tcad.cfet_coupled_operating_point import solve_cfet_np_operating_point
from models.tcad.conservation_3d import conservation_report
class Batch27Tests(unittest.TestCase):
 def setUp(self): self.g=make_grid_3d(np.linspace(0,2e-9,3),np.linspace(0,2e-9,3),np.linspace(0,2e-9,3))
 def test_sparse_poisson_zero(self):
  rho=np.zeros((3,3,3)); A,b,m=assemble_poisson_3d_sparse(self.g,rho,11.7,{"x_min":0,"x_max":0,"y_min":0,"y_max":0,"z_min":0,"z_max":0})
  self.assertEqual(A.shape,(1,1)); self.assertAlmostEqual(float(solve_poisson_3d_sparse(self.g,rho,11.7,{"x_min":0,"x_max":0,"y_min":0,"y_max":0,"z_min":0,"z_max":0})[1,1,1]),0)
 def test_flux_divergence_constant(self):
  f={"x":np.ones((2,3,3)),"y":np.ones((3,2,3)),"z":np.ones((3,3,2))}
  d=flux_divergence_3d(f,(1,1,1)); self.assertEqual(d.shape,(3,3,3)); self.assertAlmostEqual(float(np.sum(d)),0)
 def test_continuity(self):
  f={"x":np.zeros((2,3,3)),"y":np.zeros((3,2,3)),"z":np.zeros((3,3,2))}
  self.assertTrue(np.allclose(continuity_residual_3d(f,(1,1,1),np.zeros((3,3,3)),np.zeros((3,3,3))),0))
 def test_recombination(self):
  self.assertAlmostEqual(float(srh_recombination(1e20,1e20,1e16,1e-6,1e-6)),0)
  self.assertGreater(float(radiative_recombination(1e20,1e20,1e-16)),0)
  self.assertGreater(float(auger_recombination(1e20,1e20,1e-42,1e-42)),0)
 def test_state_pack(self):
  a=np.ones((2,2,2)); self.assertTrue(np.allclose(unpack_state_3d(pack_state_3d(a,a*2,a*3),a.shape)[2],a*3))
  self.assertEqual(assemble_residual_3d(a,a,a).size,24)
 def test_jacobian(self):
  J=finite_difference_jacobian(lambda x:np.array([x[0]**2,x[1]*3]),np.array([2.,4.]))
  self.assertTrue(np.allclose(J,[[4,0],[0,3]],rtol=1e-5,atol=1e-5))
 def test_gummel(self):
  init={k:np.zeros((2,2,2)) for k in ("potential_v","electron_m3","hole_m3")}
  sol,info=solve_gummel_3d(init,lambda s:s["potential_v"],lambda s:s["electron_m3"],lambda s:s["hole_m3"])
  self.assertTrue(info["converged"])
 def test_np_operating_point(self):
  f=lambda vg,vd,q:{"surface_potential_v":vg+q,"supply_current_a":vd}
  r=solve_cfet_np_operating_point(f,f,1,2,1,3,0)
  self.assertTrue(r["converged"])
 def test_conservation(self):
  f={"x":np.ones((2,3,3)),"y":np.ones((3,2,3)),"z":np.ones((3,3,2))}
  self.assertAlmostEqual(conservation_report(f,(1,1,1))["net_boundary_flux_m3_s"],0)
if __name__=="__main__": unittest.main()
