"""Illustrative starter scaffold for a future compact-model sweep.

This file deliberately does not guess a model API or fabricate output values.
Inspect the selected model module and replace the TODO before running.
"""
from pathlib import Path

def main():
    model_path = Path("models/analytical")
    if not model_path.is_dir():
        raise SystemExit("Run from repository root; models/analytical was not found.")
    print("Analytical model sources found. Select a documented API and implement a sweep.")
    print("Record bias points, terminal currents/charges, units, model revision and provenance.")

if __name__ == "__main__":
    main()
