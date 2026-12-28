# Water allocation optimization

Independent synthetic follow-on to an earlier personal water-allocation exploration. This educational study compares a continuous linear-programming baseline with a greedy allocation heuristic under seasonal supply, source compatibility, cost and priority-weighted unmet demand. No operational water-system data or original archive code is included. AI-assisted implementation prepared for review by Robert Mercer Jr.

For source s and demand region d, allocate nonnegative flow x(s,d). Minimize transport cost plus weighted unmet demand, with source capacity, compatibility and demand-balance constraints. The greedy heuristic chooses available compatible pairs in decreasing marginal benefit order. LP provides the reference optimum; no quantum optimization is claimed. Units are artificial, and the model does not represent hydraulic networks, legal allocations or operational water planning.

Run `python -m unittest discover -v` and `python model.py` from this folder after installing NumPy and SciPy using `requirements.txt`. The latter regenerates `results.csv`. A small three-scenario study illustrates sensitivity, not general performance. Future directions: stochastic seasonal planning and fairness metrics.
