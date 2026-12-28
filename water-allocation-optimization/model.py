"""Synthetic continuous allocation with a classical optimal baseline."""
import csv
import numpy as np
from scipy.optimize import linprog


def scenario(drought):
    supply=np.array([32.,24.,18.])*float(drought)
    demand=np.array([24.,20.,28.])
    costs=np.array([[1.,4.,2.],[2.,1.,5.],[4.,2.,1.]])
    compatible=np.array([[1,1,0],[1,1,1],[0,1,1]],bool)
    priority=np.array([12.,8.,5.])
    return supply,demand,costs,compatible,priority


def objective(x, demand, costs, priority):
    return float((x*costs).sum()+priority@(demand-x.sum(0)))


def feasible(x,supply,demand,compatible):
    return bool(np.all(x>=-1e-8) and np.all(x.sum(1)<=supply+1e-8) and np.all(x.sum(0)<=demand+1e-8) and np.all(abs(x[~compatible])<1e-8))


def exact(supply,demand,costs,compatible,priority):
    m,n=costs.shape; A=np.zeros((m+n,m*n))
    for s in range(m): A[s,s*n:(s+1)*n]=1
    for d in range(n): A[m+d,d::n]=1
    res=linprog((costs-priority).ravel(),A_ub=A,b_ub=np.r_[supply,demand],bounds=[(0,None) if b else (0,0) for b in compatible.ravel()],method='highs')
    if not res.success: raise RuntimeError(res.message)
    return res.x.reshape(m,n)


def greedy(supply,demand,costs,compatible,priority):
    x=np.zeros_like(costs); cap=supply.copy(); need=demand.copy()
    candidates=sorted(((priority[d]-costs[s,d],s,d) for s,d in np.argwhere(compatible)),reverse=True)
    for benefit,s,d in candidates:
        if benefit<=0: continue
        amount=min(cap[s],need[d]); x[s,d]=amount; cap[s]-=amount; need[d]-=amount
    return x


def run():
    with open('results.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(['supply_factor','lp_objective','greedy_objective','lp_unmet','greedy_unmet','lp_feasible','greedy_feasible'])
        for d in (1.,.75,.5):
            s,b,c,a,p=scenario(d); x=exact(s,b,c,a,p); y=greedy(s,b,c,a,p)
            w.writerow([d,objective(x,b,c,p),objective(y,b,c,p),float(b.sum()-x.sum()),float(b.sum()-y.sum()),feasible(x,s,b,a),feasible(y,s,b,a)])
if __name__=='__main__': run()
