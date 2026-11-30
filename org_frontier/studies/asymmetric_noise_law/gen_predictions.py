"""Writes predictions.json from laws.py (no PyPhi); committed with hypotheses.md before run.py ran."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.asymmetric_noise_law import laws

if __name__ == "__main__":
    pred = laws.predictions()
    phs = [v["km_on"] for rec in pred.values() for v in rec.values()] + [v["k1_off"] for rec in pred.values() for v in rec.values()]
    Path(__file__).with_name("predictions.json").write_text(
        json.dumps(dict(bars=dict(phi_tol=1e-6, zero_tol=1e-9), n_cells=len(laws.cells()), n_settings=len(laws.SETTINGS), cells=pred), indent=1)
    )
    print("settings", len(laws.SETTINGS), "cells", len(laws.cells()), "min phi", min(phs), "max phi", max(phs))
