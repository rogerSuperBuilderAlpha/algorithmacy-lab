"""Writes predictions.json from laws.py (no PyPhi); committed with hypotheses.md before run.py ran."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.spare_person_cut import laws

if __name__ == "__main__":
    pred = laws.predictions()
    n_free_one = sum(
        int(laws.free(m, k, s, 1))
        for m in laws.MS
        for k in range(1, m + 1)
        for s in laws.STATES
    )
    n_pairs = sum(m for m in laws.MS) * 2  # k = 1..m, both states
    Path(__file__).with_name("predictions.json").write_text(
        json.dumps(
            dict(
                bars=dict(phi_tol=1e-9, zero_tol=1e-9, positive_cut_min=1e-6),
                n_cells=len(laws.cells()),
                n_rule_state_pairs=n_pairs,
                n_free_one_person=n_free_one,
                cells=pred,
            ),
            indent=1,
        )
    )
    print("cells", len(laws.cells()), "rule-state pairs", n_pairs, "free one-person cases per cell", n_free_one)
    print("smallest closed-form phi on the grid", min(v[str(m)]["whole"] for v in pred.values() for m in laws.MS))
