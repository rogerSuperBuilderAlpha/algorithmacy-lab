"""Positions and case list for why_11011_cut26. No sia / no new Phi.

The cause-side uncut/cut ratio of SET_UNI/BI position 26 at state 11011 is
r = 4ε(1 − ε). Partition positions are the already-located 24, 25, 26, and 45.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import labels_for  # noqa: E402

W, Q, N = (3, 1, 1, 1), 4, 5
ST = (1, 1, 0, 1, 1)
POS_24, POS_25, POS_MIP, POS_ISOLATE = 24, 25, 26, 45
N_PARTS = 1061
CASES = {
    "A15a": dict(eta=0.15, eps=0.470),
    "A15b": dict(eta=0.15, eps=0.490),
    "A25a": dict(eta=0.25, eps=0.460),
    "A25b": dict(eta=0.25, eps=0.485),
}


def cause_ratio(eps: float) -> float:
    """Predicted cause-side uncut/cut ratio of position 26 at state 11011."""
    return 4.0 * eps * (1.0 - eps)


def locate():
    labels = labels_for(len(W))
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    want_mip = np.array(
        [[0, 1, 1, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 1, 1, 0, 0], [0, 1, 1, 0, 0]]
    )
    want_iso = np.array(
        [[0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0]]
    )
    found = {}
    for i, p in enumerate(parts):
        cm = np.array(p.cut_matrix(N), dtype=int)
        if np.array_equal(cm, want_mip):
            found["mip"] = i
        if np.array_equal(cm, want_iso):
            found["isolate"] = i
    return len(parts), found


def predict_case(name):
    c = CASES[name]
    return dict(
        case=name,
        eta=c["eta"],
        eps=c["eps"],
        st=ST,
        state="11011",
        pos_mip=POS_MIP,
        pos_isolate=POS_ISOLATE,
        ratio=cause_ratio(c["eps"]),
    )


if __name__ == "__main__":
    n, found = locate()
    print(f"SET_UNI/BI n={n} mip_pos={found.get('mip')} isolate_pos={found.get('isolate')}")
    for name in CASES:
        p = predict_case(name)
        print(f"{p['case']} 11011 eta={p['eta']} eps={p['eps']} pos=26 ratio={p['ratio']:.10f}")
