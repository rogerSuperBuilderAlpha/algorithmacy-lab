"""Writes predictions.json from laws.py (no PyPhi); committed with hypotheses.md before org_frontier/studies/threshold_below_m/run.py ran."""
import json
from pathlib import Path

from org_frontier.studies.threshold_below_m import laws

if __name__ == "__main__":
    pred = laws.predictions()
    n_pos = sum(laws.positive(m, k, s) for m in laws.MS_WHOLE for k in range(1, m + 1) for s in laws.STATES)
    n_all = sum(1 for m in laws.MS_WHOLE for k in range(1, m + 1) for s in laws.STATES)
    Path(__file__).with_name("predictions.json").write_text(json.dumps(dict(bars=dict(phi_tol=1e-9, whole_tol=1e-6, zero_tol=1e-9, positive_rules=n_pos, rules=n_all), cells=pred), indent=1))
    print("positive (m,k,state):", n_pos, "of", n_all, "rule-state pairs for m = 2..5")
    print("smallest predicted whole phi:", min(v[str(m)]["whole"] for v in pred.values() for m in laws.MS_WHOLE))
