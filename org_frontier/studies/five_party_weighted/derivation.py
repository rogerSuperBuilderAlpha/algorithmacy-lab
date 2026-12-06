"""Table-only ones-class step predictions for five-party weighted rules.

No PyPhi / sia calls. Uses step() and g_of from weighted_step_test/derivation.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step

# Least-pivotal parties are the weight-1 parties in every locked case (smallest g drop from all-on).
# Node 0 is S; party i has row i+1.
CASES = {
    "A15": dict(w=(3, 1, 1, 1, 1), q=4, eta=0.15, window=(0.4813192, 0.4815192), weight1_rows=(2, 3, 4, 5)),
    "A30": dict(w=(3, 1, 1, 1, 1), q=4, eta=0.30, window=(0.4834849, 0.4836849), weight1_rows=(2, 3, 4, 5)),
    "B15": dict(w=(2, 2, 1, 1, 1), q=4, eta=0.15, window=(0.4877846, 0.4879846), weight1_rows=(3, 4, 5)),
    "C15": dict(w=(2, 1, 1, 1, 1), q=3, eta=0.15, window=(0.4905364, 0.4907364), weight1_rows=(2, 3, 4, 5)),
}


def predict_case(name):
    c = CASES[name]
    w, q, eta = c["w"], c["q"], c["eta"]
    n = len(w)
    ones = step(w, q, eta, "ones")
    zeros = step(w, q, eta, "zeros")
    st = tuple([1] * (n + 1))
    return {
        "case": name,
        "w": w,
        "q": q,
        "eta": eta,
        "eps": ones,
        "ones_class": ones,
        "zeros_class": zeros,
        "st": st,
        "state": "1" * (n + 1),
        "window": c["window"],
        "weight1_rows": c["weight1_rows"],
    }


if __name__ == "__main__":
    for name in ("A15", "A30", "B15", "C15"):
        p = predict_case(name)
        print(
            f"{p['case']} w={'-'.join(map(str, p['w']))} q={p['q']} eta={p['eta']} "
            f"pred={p['eps']:.16f} zeros={p['zeros_class']:.10f} "
            f"window=({p['window'][0]:.7f}, {p['window'][1]:.7f}]"
        )
