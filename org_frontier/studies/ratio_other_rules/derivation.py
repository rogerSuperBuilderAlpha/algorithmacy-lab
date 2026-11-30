"""Formula and case list for ratio_other_rules. No sia / no new Phi.

The predicted cause-side uncut/cut ratio of SET_UNI/BI position 24 is
r = 4ε(1 − ε), for state 11101 of (3,1,1,1) and for the same-numbered
cut of state 11110 of (2,1,1,1).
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

W_S, Q_S, ST_S, STATE_S = (3, 1, 1, 1), 4, (1, 1, 1, 0, 1), "11101"
W_R, Q_R, ST_R, STATE_R = (2, 1, 1, 1), 3, (1, 1, 1, 1, 0), "11110"
N, POS_24, POS_ISOLATE, N_PARTS = 5, 24, 301, 1061
CASES = {
    "S15a": dict(kind="S", eta=0.15, eps=0.470),
    "S15b": dict(kind="S", eta=0.15, eps=0.490),
    "S25a": dict(kind="S", eta=0.25, eps=0.460),
    "S25b": dict(kind="S", eta=0.25, eps=0.485),
    "R15": dict(kind="R", eta=0.15, eps=0.470),
    "R30": dict(kind="R", eta=0.30, eps=0.476),
}


def cause_ratio(eps: float) -> float:
    """Predicted cause-side uncut/cut ratio of position 24."""
    return 4.0 * eps * (1.0 - eps)


def locate():
    labels = labels_for(4)
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    want_24 = np.array(
        [[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]
    )
    want_iso = np.array(
        [[0, 0, 0, 1, 0], [0, 0, 0, 1, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 0, 0, 1, 0]]
    )
    found = {}
    for i, p in enumerate(parts):
        cm = np.array(p.cut_matrix(N), dtype=int)
        if np.array_equal(cm, want_24):
            found["pos24"] = i
        if np.array_equal(cm, want_iso):
            found["isolate"] = i
    return len(parts), found


def predict_case(name):
    c = CASES[name]
    if c["kind"] == "S":
        w, q, st, state = W_S, Q_S, ST_S, STATE_S
    else:
        w, q, st, state = W_R, Q_R, ST_R, STATE_R
    return dict(
        case=name,
        kind=c["kind"],
        w=w,
        q=q,
        eta=c["eta"],
        eps=c["eps"],
        st=st,
        state=state,
        pos=POS_24,
        pos_isolate=POS_ISOLATE if c["kind"] == "S" else None,
        ratio=cause_ratio(c["eps"]),
    )


if __name__ == "__main__":
    n, found = locate()
    print(f"SET_UNI/BI n={n} pos24={found.get('pos24')} isolate_pos={found.get('isolate')}")
    for name in CASES:
        p = predict_case(name)
        print(f"{p['case']} {p['state']} w={p['w']} eta={p['eta']} eps={p['eps']} pos=24 ratio={p['ratio']:.10f}")
