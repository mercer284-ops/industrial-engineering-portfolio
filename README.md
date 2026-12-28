# Industrial Engineering Research

**Robert Mercer Jr. | Operations research, optimization and AI-assisted systems engineering**

This portfolio documents independent, preliminary experiments in mathematical modeling, computational optimization and scientific decision support. The emphasis is on transparent assumptions, reproducible results and honest limitations.

## Research portfolio

| Project | Method | What the experiment demonstrates |
|---|---|---|
| [Logistics optimization benchmarks](logistics-optimization-benchmarks/README.md) | MILP (HiGHS) vs. QUBO with classical simulated annealing | A seeded assignment benchmark; compares feasibility, objective gap and runtime |
| [Water allocation optimization](water-allocation-optimization/README.md) | Linear programming vs. greedy heuristic | Synthetic allocation under three supply scenarios |
| [Quantum algorithm notebooks](quantum-algorithm-notebooks/README.md) | NumPy statevector simulation | Bell-state preparation, QFT and Grover amplitude amplification |

### Featured experiment: logistics optimization

The preliminary 15-instance benchmark uses five independently seeded cost matrices at each problem size. All reported annealing solutions were feasible, but relative to the optimal MILP reference the mean objective gap rose from **0.00%** (3 × 3) to **7.60%** (5 × 5) and **51.98%** (7 × 7). These observations motivate a follow-on study of penalty sensitivity, alternative move neighborhoods and specialized assignment baselines. They do not demonstrate quantum advantage or establish general scaling.

See [formulation](logistics-optimization-benchmarks/docs/formulation.md) and [committed results](logistics-optimization-benchmarks/results/summary.csv).

## Applied systems engineering case studies

- [QueueLab](applied-systems-engineering/queuelab/README.md): exploratory synthetic service-operations simulator; prior private prototype, not a deployed client product.
- [KIDINNU](applied-systems-engineering/kidinnu/README.md): galaxy morphology, data provenance and human-in-the-loop scientific observation.

These are documentation-only case studies of AI-assisted application development, separate from the executable research examples.

## Reproduce and interpret

See [reproducibility instructions](REPRODUCIBILITY.md). Unit tests and deterministic result comparisons run through GitHub Actions. Timing varies with hardware.

## Scope and contribution

Projects use independently prepared synthetic inputs or mathematical examples. No employer/client records, proprietary source, private application URLs or operational data are intended for inclusion. The executable examples and case-study materials were prepared with AI assistance for Robert Mercer Jr.'s review; this portfolio does not assert independent implementation or peer review. The owner should confirm authorship and publication rights before any public release.

This portfolio is prepared for public review without an open-source license. No general permission to reuse or redistribute the code is granted; GitHub's standard public-repository terms apply when published.
