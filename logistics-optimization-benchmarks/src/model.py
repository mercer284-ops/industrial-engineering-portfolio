"""Independent synthetic one-to-one delivery assignment model."""
from dataclasses import dataclass
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

@dataclass(frozen=True)
class Result:
    assignment: np.ndarray
    feasible: bool
    cost: float
    energy: float


def generate(n: int, seed: int) -> np.ndarray:
    if n < 2:
        raise ValueError('n must be at least two')
    return np.random.default_rng(seed).integers(1, 100, size=(n,n))


def feasible(x: np.ndarray) -> bool:
    return bool(np.all((x == 0) | (x == 1)) and np.all(x.sum(0) == 1) and np.all(x.sum(1) == 1))


def penalty(c: np.ndarray) -> int:
    return int(c.shape[0] * c.max()) + 1


def energy(x: np.ndarray, c: np.ndarray, p: int) -> float:
    return float((c*x).sum() + p * (((x.sum(0)-1)**2).sum() + ((x.sum(1)-1)**2).sum()))


def exact(c: np.ndarray) -> Result:
    n = len(c)
    a = np.zeros((2*n,n*n))
    for i in range(n):
        a[i,i*n:(i+1)*n] = 1
        a[n+i,i::n] = 1
    sol = milp(c.astype(float).ravel(), integrality=np.ones(n*n), bounds=Bounds(0,1), constraints=LinearConstraint(a,1,1))
    if sol.status != 0 or sol.x is None:
        raise RuntimeError(f'MILP optimum not established: status {sol.status}')
    x = np.rint(sol.x).astype(int).reshape(n,n)
    if not feasible(x):
        raise RuntimeError('MILP returned infeasible rounded result')
    return Result(x, True, float((x*c).sum()), energy(x,c,penalty(c)))


def anneal(c: np.ndarray, seed: int, steps: int = 6000, restarts: int = 8) -> Result:
    if steps < 2 or restarts < 1:
        raise ValueError('steps >= 2 and restarts >= 1 required')
    n = len(c); p = penalty(c); rng = np.random.default_rng(seed)
    best = None; best_e = float('inf')
    temperatures = np.geomspace(4*p, 0.1, steps)
    for _ in range(restarts):
        x = rng.integers(0,2,size=(n,n)); rows=x.sum(1); cols=x.sum(0)
        e = energy(x,c,p)
        if e < best_e: best_e=e; best=x.copy()
        indices = rng.integers(0,n,size=(steps,2)); draws=rng.random(steps)
        for (i,j), t, u in zip(indices, temperatures, draws):
            d=1-2*x[i,j]
            delta = d*c[i,j] + p*(2*d*(rows[i]+cols[j]-2)+2)
            if delta <= 0 or u < np.exp(-delta/t):
                x[i,j] += d; rows[i] += d; cols[j] += d; e += delta
                if e < best_e: best_e=e; best=x.copy()
    assert best is not None
    assert best_e == energy(best,c,p)
    return Result(best, feasible(best), float((best*c).sum()), best_e)
