"""Run reproducible assignment benchmarks and aggregate observed results."""
from pathlib import Path
from time import perf_counter
import csv
import statistics
from src.model import generate, exact, anneal


def main():
    out=Path(__file__).resolve().parent.parent/'results'; out.mkdir(exist_ok=True)
    rows=[]
    for n in (3,5,7):
        for seed in range(5):
            c=generate(n,seed)
            start=perf_counter(); ref=exact(c); exact_time=perf_counter()-start
            start=perf_counter(); sa=anneal(c,seed+1000); sa_time=perf_counter()-start
            rows.append(dict(n=n,instance_seed=seed,anneal_seed=seed+1000,milp_cost=ref.cost,milp_seconds=round(exact_time,6),sa_feasible=sa.feasible,sa_cost=sa.cost if sa.feasible else '',sa_energy=sa.energy,sa_seconds=round(sa_time,6),gap_percent=round(100*(sa.cost-ref.cost)/ref.cost,4) if sa.feasible else ''))
    def write(path,data):
        with path.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=data[0].keys(),lineterminator="\n"); w.writeheader(); w.writerows(data)
    write(out/'benchmark.csv',rows)
    summary=[]
    for n in (3,5,7):
        r=[x for x in rows if x['n']==n]; valid=[x for x in r if x['sa_feasible']]
        summary.append(dict(n=n,instances=len(r),sa_feasible_count=len(valid),mean_gap_percent_feasible=round(statistics.mean(x['gap_percent'] for x in valid),4) if valid else '',mean_milp_seconds=round(statistics.mean(x['milp_seconds'] for x in r),6),mean_sa_seconds=round(statistics.mean(x['sa_seconds'] for x in r),6)))
    write(out/'summary.csv',summary)
    print((out/'summary.csv').read_text())
if __name__=='__main__': main()
