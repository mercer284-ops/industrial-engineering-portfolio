import unittest,numpy as np
from circuits import *
class TestCircuits(unittest.TestCase):
    def test_bell(self): np.testing.assert_allclose(bell(),np.array([1,0,0,1])/np.sqrt(2),atol=1e-12)
    def test_qft_unitary(self): np.testing.assert_allclose(qft().conj().T@qft(),np.eye(4),atol=1e-12)
    def test_qft_inverse(self):
        v=np.array([1,2j,3,4j])/np.sqrt(30);np.testing.assert_allclose(qft().conj().T@qft()@v,v,atol=1e-12)
    def test_grover(self):
        for m in range(4):np.testing.assert_allclose(probabilities(grover(m)),np.eye(4)[m],atol=1e-12)
