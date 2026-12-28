# Quantum algorithm notebooks

Original AI-assisted educational demonstrations of Bell-state preparation, a two-qubit quantum Fourier transform (QFT), and a two-qubit Grover search. These are independent NumPy statevector simulations rather than copied IBM coursework or actual quantum-device runs. They demonstrate the mathematical operations only; no performance claims or quantum advantage are made.

Run `python -m unittest discover -v` after installing NumPy via `requirements.txt`. Open the notebook in Jupyter (separately installed) or run `python circuits.py` to see probabilities. The notebook imports the same tested functions. Future work: reproduce equivalent circuits with Qiskit and compare execution noise against the ideal statevectors.
