"""Partition-order derivation for why_11110_negative_mip. No sia / no new Phi.

Prints the SET_UNI/BI index of the reported 11110 cut and of the later isolate-off cut.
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

W, Q = (3, 1, 1, 1), 4
ST = (1, 1, 1, 1, 0)
N = 5
POS_MIP = 24
POS_ISOLATE = 152
CASES = {
    "A10a": dict(eta=0.10, eps=0.474, st=ST),
    "A10b": dict(eta=0.10, eps=0.476, st=ST),
    "A30a": dict(eta=0.30, eps=0.474, st=ST),
    "A30b": dict(eta=0.30, eps=0.476, st=ST),
}


def _cm(p):
    return np.array(p.cut_matrix(N), dtype=int)


def locate():
    labels = labels_for(len(W))
    parts = list(new_big_phi.system_partitions(tuple(range(N)), node_labels=labels))
    want_mip = np.array(
        [[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]
    )
    want_iso = np.array(
        [[0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]
    )
    found = {}
    for i, p in enumerate(parts):
        cm = _cm(p)
        if np.array_equal(cm, want_mip):
            found["mip"] = i
        if np.array_equal(cm, want_iso):
            found["isolate"] = i
    return len(parts), found


def predict_case(name):
    c = CASES[name]
    return dict(case=name, eta=c["eta"], eps=c["eps"], st=c["st"], pos_mip=POS_MIP, pos_isolate=POS_ISOLATE)


if __name__ == "__main__":
    n, found = locate()
    print(f"SET_UNI/BI n={n} mip_pos={found.get('mip')} isolate_pos={found.get('isolate')}")
    for name in CASES:
        p = predict_case(name)
        print(f"{p['case']} 11110 eta={p['eta']} eps={p['eps']} pos={p['pos_mip']}")
