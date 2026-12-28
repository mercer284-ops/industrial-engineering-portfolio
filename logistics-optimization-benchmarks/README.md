# Logistics optimization benchmarks

Independent synthetic research prototype comparing a classical mixed-integer linear programming (MILP) solution with a quadratic unconstrained binary optimization (QUBO) formulation solved by classical simulated annealing (SA). This is a preliminary academic portfolio project, not a deployed logistics product or publication. No employer or client code, records, datasets, or operational parameters are included.

## Research question

How does a QUBO-based heuristic compare with an exact MILP baseline in objective quality, feasibility, and time on synthetic one-to-one delivery assignment instances as size increases?

Each instance assigns n artificial shipments to n artificial vehicles, using a nonnegative integer cost matrix generated from a fixed seed. These are abstract costs, not route distances or real vehicle operations. The problem is a special case of logistics allocation, not a complete logistics network model. See [formulation](docs/formulation.md).

## Reproduce

Python 3.11+ recommended; tested using the versions in `requirements.txt`.

```bash
python -m venv .venv
# activate your virtual environment
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m experiments.run
```

The runner writes `results/benchmark.csv` and `results/summary.csv`. Repeat timings will vary by machine. SA is a classical algorithm; the results do not measure quantum performance or establish quantum advantage. No solver credentials or network calls are needed at runtime.

## Status

Private staging candidate; public release and license require the owner's approval. AI-assisted implementation prepared for Robert Mercer Jr.; review and validate before representing the project in an academic application. No third-party original archive contents were copied.

## Initial benchmark observations

15 instances (five seeds per size), 6,000 temperature steps and eight restarts per instance. All annealing solutions satisfied the assignment constraints. Mean feasible objective gaps from the optimal MILP reference were 0.00% (3 × 3), 7.60% (5 × 5), and 51.98% (7 × 7). Results are preliminary, generated with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0; timings are hardware-dependent. The heuristic's strong penalty and single-bit neighborhood may impede search. No general scaling claim follows from 15 instances. Investigate penalty sensitivity, alternative neighborhoods, and comparison with a specialized assignment solver next.
