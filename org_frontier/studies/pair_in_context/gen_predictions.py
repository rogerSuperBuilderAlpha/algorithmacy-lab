"""Writes predictions.json from laws.py (no PyPhi). Run before org_frontier/studies/pair_in_context/run.py; committed with hypotheses.md first."""
import json
from pathlib import Path

from org_frontier.studies.pair_in_context import laws

if __name__ == "__main__":
    pred = laws.predictions()
    Path(__file__).with_name("predictions.json").write_text(json.dumps(dict(
        bars=dict(phi_tol=1e-9, triad_tol=1e-6, zero_tol=1e-9), cells=pred), indent=1))
    n = len(pred)
    print("cells", n, "triad_above_best_pair", sum(v["triad_above_best_pair"] for v in pred.values()),
          "ties standalone", sum(v["standalone"]["tie"] for v in pred.values()), "ties ctx1", sum(v["ctx1"]["tie"] for v in pred.values()),
          "ties ctx2", sum(v["ctx2"]["tie"] for v in pred.values()))
