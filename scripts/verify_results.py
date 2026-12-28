"""Re-run the committed educational benchmarks without changing tracked baselines."""
from pathlib import Path
import csv
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = {
    "logistics-optimization-benchmarks": (
        ["-m", "unittest", "discover", "-s", "tests", "-v"],
        ["-m", "experiments.run"],
        {"results/benchmark.csv": {"milp_seconds", "sa_seconds"},
         "results/summary.csv": {"mean_milp_seconds", "mean_sa_seconds"}},
    ),
    "water-allocation-optimization": (
        ["-m", "unittest", "discover", "-v"],
        ["model.py"],
        {"results.csv": set()},
    ),
    "quantum-algorithm-notebooks": (
        ["-m", "unittest", "discover", "-v"],
        ["circuits.py"],
        {},
    ),
}


def run(args, directory):
    subprocess.run([sys.executable, *args], cwd=directory, check=True)


def rows(path, ignored):
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or not ignored.issubset(reader.fieldnames):
            raise ValueError(f"Invalid CSV header: {path}")
        columns = tuple(k for k in reader.fieldnames if k not in ignored)
        records = [
            tuple(record[column] for column in columns) for record in reader
        ]
        return columns, records


def main():
    with tempfile.TemporaryDirectory(prefix="ie-reproduction-") as tmp:
        for name, (test, experiment, baselines) in PROJECTS.items():
            copied = Path(tmp) / name
            shutil.copytree(ROOT / name, copied,
                            ignore=shutil.ignore_patterns(".venv", "__pycache__", ".ipynb_checkpoints"))
            expected = {
                path: rows(ROOT / name / path, ignored)
                for path, ignored in baselines.items()
            }
            run(test, copied)
            run(experiment, copied)
            for path, ignored in baselines.items():
                actual = rows(copied / path, ignored)
                if actual != expected[path]:
                    raise AssertionError(f"Non-timing results differ: {name}/{path}")
                print(f"MATCH: {name}/{path} ({len(actual[1])} rows)", flush=True)
    print("All experiments and unit tests passed.", flush=True)


if __name__ == "__main__":
    main()
