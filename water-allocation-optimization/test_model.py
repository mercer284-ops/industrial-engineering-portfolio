import unittest
from model import scenario,exact,greedy,feasible,objective
class TestAllocation(unittest.TestCase):
    def test_scenarios(self):
        for d in (1,.75,.5,0):
            s,b,c,a,p=scenario(d); x=exact(s,b,c,a,p); y=greedy(s,b,c,a,p)
            self.assertTrue(feasible(x,s,b,a)); self.assertTrue(feasible(y,s,b,a)); self.assertLessEqual(objective(x,b,c,p),objective(y,b,c,p)+1e-8)
    def test_zero_supply(self):
        s,b,c,a,p=scenario(0); self.assertAlmostEqual(exact(s,b,c,a,p).sum(),0)
