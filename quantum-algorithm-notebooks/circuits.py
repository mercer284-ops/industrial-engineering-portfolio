"""Two-qubit statevector demonstrations (basis |00>, |01>, |10>, |11>)."""
import numpy as np
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])

def bell(): return CNOT@np.kron(H,np.eye(2))@np.array([1,0,0,0])
def qft(n=4):
    j=np.arange(n);return np.exp(2j*np.pi*np.outer(j,j)/n)/np.sqrt(n)
def grover(marked=2):
    if not 0<=marked<4: raise ValueError('marked index must be in [0,3]')
    s=np.ones(4)/2; oracle=np.eye(4);oracle[marked,marked]=-1
    return (2*np.outer(s,s)-np.eye(4))@oracle@s

def probabilities(v): return np.abs(v)**2
if __name__=='__main__':
    print('Bell:',probabilities(bell())); print('QFT |01>:',probabilities(qft()@np.array([0,1,0,0]))); print('Grover |10>:',probabilities(grover()))
