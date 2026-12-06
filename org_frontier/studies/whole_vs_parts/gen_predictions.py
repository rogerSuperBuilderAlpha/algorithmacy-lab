"""Writes predictions.json from laws.py (no PyPhi); committed with hypotheses.md before org_frontier/studies/whole_vs_parts/run.py ran."""
import json
from pathlib import Path

from org_frontier.studies.whole_vs_parts import laws

if __name__ == "__main__":
    pred = laws.predictions()
    Path(__file__).with_name("predictions.json").write_text(json.dumps(dict(bars=dict(phi_tol=1e-9, whole_tol=1e-6, zero_tol=1e-9, min_gap=1e-6), cells=pred), indent=1))
    for m in laws.MS:
        v = [c[str(m)] for c in pred.values()]
        from collections import Counter
        print(m, "whole above best part", sum(x["whole_above_best_part"] for x in v), "of", len(v), "main complex classes", dict(Counter(x["main_complex_class"] for x in v)),
              "min top gap", min(x["top_gap"] for x in v), "min whole gap", min(x["whole_gap"] for x in v), "whole above next smaller", sum(x["whole_above_next"] for x in v), "min next gap", min(x["next_gap"] for x in v))
