import itertools
import unittest
import numpy as np
from src.model import generate, exact, anneal, feasible, energy, penalty

class TestAssignment(unittest.TestCase):
    def test_exact_matches_enumeration(self):
        c = generate(4,42)
        minimum = min(sum(c[i,j] for i,j in enumerate(p)) for p in itertools.permutations(range(4)))
        self.assertEqual(exact(c).cost,minimum)
    def test_qubo_global_minimum(self):
        c=generate(3,7); p=penalty(c); best=exact(c).cost
        for bits in itertools.product((0,1), repeat=9):
            x=np.array(bits).reshape(3,3)
            self.assertGreaterEqual(energy(x,c,p),best)
            if energy(x,c,p)==best: self.assertTrue(feasible(x))
    def test_seed_reproducibility(self):
        c=generate(3,1)
        a=anneal(c,5,steps=500,restarts=3); b=anneal(c,5,steps=500,restarts=3)
        np.testing.assert_array_equal(a.assignment,b.assignment)
        self.assertEqual(a.energy,energy(a.assignment,c,penalty(c)))
    def test_infeasible_assignment(self):
        self.assertFalse(feasible(np.zeros((3,3),int)))
if __name__=='__main__': unittest.main()
