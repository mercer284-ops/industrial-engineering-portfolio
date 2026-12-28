# Mathematical formulation

Let x[i,j] be a binary variable equal to one when vehicle j is assigned shipment i. Let c[i,j] be a nonnegative synthetic assignment cost.

Minimize sum(i,j) c[i,j] x[i,j], subject to sum(j) x[i,j]=1 for every shipment i and sum(i) x[i,j]=1 for every vehicle j. The MILP baseline uses SciPy's `milp` with HiGHS. An optimum is accepted only when solver status indicates optimality and the rounded assignment is feasible.

The QUBO energy is the same objective plus P times the sum of squared row and column constraint residuals. P is set to n times the maximum cost plus one, which exceeds the cost of any feasible assignment. Every infeasible binary assignment has an integer residual of magnitude at least one, so its energy exceeds that of a feasible assignment. This ensures feasibility at the global energy minimum but does not guarantee a heuristic finds it.

Use one-bit flips and Metropolis acceptance with a geometric cooling schedule and reproducible random restarts. Report infeasible runs explicitly; objective gaps are calculated only for feasible results relative to a certified optimum. Benchmark time includes model construction plus solving, but not data generation or file output. A specialized assignment algorithm is another relevant classical baseline for future work. The strong penalty can impair SA search; penalty sensitivity and larger more realistic problems are future research directions. This is an educational baseline, not a claim of quantum advantage.
