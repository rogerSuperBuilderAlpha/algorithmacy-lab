"""Writes predictions.json from laws.py (no PyPhi); committed with hypotheses.md before org_frontier/studies/triad_in_context/run.py ran."""
import json
from pathlib import Path

from org_frontier.studies.triad_in_context import laws

if __name__ == "__main__":
    pred = laws.predictions()
    Path(__file__).with_name("predictions.json").write_text(json.dumps(dict(bars=dict(phi_tol=1e-9, whole_tol=1e-6, zero_tol=1e-9, min_gap=1e-6), cells=pred), indent=1))
    for key in ("2,1", "2,2", "3,1", "1,3"):
        v = [c[key] for c in pred.values()]
        print(key, "hub->people", sum(x["family"] == "hub->people" for x in v), "effect binds", sum(x["binding"] == "effect" for x in v), "min gap", min(x["gap"] for x in v))
