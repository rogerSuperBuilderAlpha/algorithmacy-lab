"""Partition-order derivation for sister_11110_states. No sia / no new Phi.

Prints the SET_UNI/BI index of the 11101 and 11011 cuts used in the hypotheses.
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
POS_24 = 24
POS_45 = 45
POS_301 = 301
CASES = {
    "A10": dict(eta=0.10, eps=0.474, st=(1, 1, 1, 0, 1), state="11101", pred_pos=POS_24, iso_pos=POS_301),
    "A30": dict(eta=0.30, eps=0.476, st=(1, 1, 1, 0, 1), state="11101", pred_pos=POS_24, iso_pos=POS_301),
    "B10": dict(eta=0.10, eps=0.474, st=(1, 1, 0, 1, 1), state="11011", pred_pos=POS_45, iso_pos=POS_45),
    "B30": dict(eta=0.30, eps=0.476, st=(1, 1, 0, 1, 1), state="11011", pred_pos=POS_45, iso_pos=POS_45),
}


def locate():
    labels = labels_for(len(W))
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    want = {
        "pos24": np.array([[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]),
        "pos45": np.array([[0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0]]),
        "pos301": np.array([[0, 0, 0, 1, 0], [0, 0, 0, 1, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 0, 0, 1, 0]]),
    }
    found = {}
    for i, p in enumerate(parts):
        cm = np.array(p.cut_matrix(N), dtype=int)
        for k, wcm in want.items():
            if np.array_equal(cm, wcm):
                found[k] = i
    return len(parts), found


def predict_case(name):
    c = CASES[name]
    return dict(case=name, **c)


if __name__ == "__main__":
    n, found = locate()
    print(f"SET_UNI/BI n={n} pos24={found.get('pos24')} pos45={found.get('pos45')} pos301={found.get('pos301')}")
    for name in CASES:
        p = predict_case(name)
        print(f"{p['case']} {p['state']} eta={p['eta']} eps={p['eps']} pos={p['pred_pos']}")
