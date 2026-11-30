"""Table-only predictions around the early-offset switch points.

No PyPhi / sia calls. Reuses the already-committed solvers in
early_offset_formula.derivation (predict_01111, predict_10000).
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.early_offset_formula.derivation import (  # noqa: E402
    predict_01111,
    predict_10000,
)

# Locked scored cases. Windows include both the predicted place and the
# ones-class place. Chosen so that, on the early side, the two places are
# more than 10^{-6} apart (at the derived switches themselves the offset
# is smaller than that, so a 10^{-6} bracket could not tell them apart).
CASES = {
    "A17": dict(state="01111", st=(0, 1, 1, 1, 1), eta=0.17, window=(0.49415, 0.49616)),
    "A18": dict(state="01111", st=(0, 1, 1, 1, 1), eta=0.18, window=(0.49373, 0.49573)),
    "B206": dict(state="10000", st=(1, 0, 0, 0, 0), eta=0.206, window=(0.49262, 0.49463)),
    "B212": dict(state="10000", st=(1, 0, 0, 0, 0), eta=0.212, window=(0.49238, 0.49438)),
}


def predict_case(name):
    c = CASES[name]
    fn = predict_01111 if c["state"] == "01111" else predict_10000
    p = fn(c["eta"])
    p.update(case=name, st=c["st"], window=c["window"])
    return p


if __name__ == "__main__":
    for name in ("A17", "A18", "B206", "B212"):
        p = predict_case(name)
        print(
            f"{p['case']} {p['state']} eta={p['eta']} "
            f"pred={p['eps']:.16f} ones={p['ones_class']:.16f} "
            f"offset={p['offset']:.4e} window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
