# Reproducibility and interpretation

## Environment

Validated with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The computational examples do not require API keys, external datasets or quantum hardware. Create an isolated virtual environment and install the pinned numerical dependencies:

```bash
python -m venv .venv
# activate .venv for your shell
python -m pip install -r logistics-optimization-benchmarks/requirements.txt
python scripts/verify_results.py
```

Run from the repository root. The verifier copies the three executable projects into a temporary directory, executes their unit tests, regenerates the two experiments and checks the non-timing CSV fields against the committed baselines. Existing tracked results are not overwritten. It also executes the quantum example as a script; open the notebook in Jupyter (install separately) for interactive exploration.

GitHub Actions runs the same verifier alongside per-project tests. A successful comparison establishes deterministic reproduction for these fixtures and pinned dependencies, not external validation or generalization.

## Context for each result

- Logistics: 15 synthetic assignment instances, five seeds per size. MILP is the exact reference; report feasibility and the feasible objective gap separately. Runtime varies by machine. A specialized assignment solver, alternative neighborhoods and repeated timing trials are sensible next experiments.
- Water: three deliberately small synthetic supply scenarios. Both methods achieved the same objective in these fixtures; this does not imply greedy is generally optimal. Add heterogeneous and adversarial instances before broad conclusions.
- Quantum statevectors: ideal two-qubit mathematical examples. No real-device noise, execution credits, hardware measurements or performance claims.
- QueueLab and KIDINNU: documentation case studies; no published application source or independent application validation is implied by these tests.

## Results reporting

The committed CSVs are illustrative baseline results. Do not replace them with favorable-only runs. Keep input seeds, solver parameters, environment, feasibility and uncertainty visible. If a future methodology changes, preserve the original baseline and record the change. Raw timing fields are retained for context but excluded from deterministic comparisons.
