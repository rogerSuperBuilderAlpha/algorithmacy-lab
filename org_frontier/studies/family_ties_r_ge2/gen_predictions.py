"""Writes predictions.json from laws.py (no PyPhi); committed with hypotheses.md before run.py ran."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from org_frontier.studies.family_ties_r_ge2 import laws

if __name__ == "__main__":
    recs = laws.predictions()
    groups = [r for r in recs if r["kind"] == "group"]
    ties = [r for r in groups if r["tag"] == "tie"]
    pairs = [r for r in recs if r["kind"] == "pair"]
    payload = dict(
        bars=dict(phi_tol=1e-9, cut_must_not_be_both=True, double_margin=0.05),
        n_group=len(groups),
        n_group_ties=len(ties),
        n_pair_controls=len(pairs),
        cells=recs,
    )
    Path(__file__).with_name("predictions.json").write_text(json.dumps(payload, indent=1))
    print("group cells:", len(groups), "of which ties:", len(ties), "pair controls:", len(pairs))
    print("sample q* (r=2,b=0,p=0.07):", next(r["q"] for r in ties if r["r"]==2 and r["b"]==0 and r["p"]==0.07))
    print("smallest undoubled tie phi:", min(r["phi"] for r in ties))
    print("largest undoubled tie phi:", max(r["phi"] for r in ties))
