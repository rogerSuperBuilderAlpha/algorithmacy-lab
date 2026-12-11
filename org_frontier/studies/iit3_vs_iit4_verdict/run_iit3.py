"""IIT 3.0 side of O05: whole-system big-Φ (PyPhi 1.2.0) on the 256 strict-mediation forms.

Hypotheses locked in hypotheses.md (commit 808f925a). Needs its own environment (PyPhi 1.2.0 is the last
IIT 3.0 release and does not import alongside the repo's IIT 4.0 pin):

    uv venv --python 3.9 iit3-venv
    uv pip install --python iit3-venv/bin/python "pyphi==1.2.0" "numpy<1.24" "scipy<1.11" "networkx<3"
    PYPHI_WELCOME_OFF=yes iit3-venv/bin/python org_frontier/studies/iit3_vs_iit4_verdict/run_iit3.py

Standalone on purpose (no repo imports). The enumeration copies org_frontier/corpus/population.py exactly
(same table order and labels); analyze.py checks the labels line up.
Writes results/iit3_phi.csv.
"""
import csv
import os
import time

import numpy as np
import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL_CONCEPT_EVALUATION = False
pyphi.config.PARALLEL_CUT_EVALUATION = False
pyphi.config.PARALLEL_COMPLEX_EVALUATION = False

HERE = os.path.dirname(os.path.abspath(__file__))
N = 3


def enumerate_family():
    ones = [(o0, o1) for o0 in (0, 1) for o1 in (0, 1)]
    twos = [tuple((m >> k) & 1 for k in range(4)) for m in range(16)]
    for iw, tw in enumerate(ones):
        for ic, tc in enumerate(ones):
            for is_, ts in enumerate(twos):
                rules = [
                    (lambda x, t=tw: t[x[1]]),
                    (lambda x, t=ts: t[x[0] | (x[2] << 1)]),
                    (lambda x, t=tc: t[x[1]]),
                ]
                yield "W%d_S%d_C%d" % (iw, is_, ic), rules


def tpm_cm(rules):
    tpm = np.zeros((2 ** N, N))
    for s in range(2 ** N):
        cur = tuple((s >> i) & 1 for i in range(N))
        for j in range(N):
            tpm[s, j] = rules[j](cur)
    cm = np.zeros((N, N), dtype=int)
    for j in range(N):
        for i in range(N):
            for s in range(2 ** N):
                cur = [(s >> k) & 1 for k in range(N)]
                fl = list(cur)
                fl[i] ^= 1
                if rules[j](tuple(cur)) != rules[j](tuple(fl)):
                    cm[i, j] = 1
                    break
    return tpm, cm


def main():
    t0 = time.time()
    rows = []
    for k, (label, rules) in enumerate(enumerate_family()):
        tpm, cm = tpm_cm(rules)
        net = pyphi.Network(tpm, cm=cm)
        reach = sorted({int(sum(int(tpm[s, j]) << j for j in range(N))) for s in range(2 ** N)})
        best, best_state = 0.0, ""
        per_state = []
        for idx in reach:
            st = tuple((idx >> i) & 1 for i in range(N))
            phi = float(pyphi.compute.phi(pyphi.Subsystem(net, st, range(N))))
            per_state.append("%s:%.6f" % ("".join(map(str, st)), phi))
            if phi > best:
                best, best_state = phi, "".join(map(str, st))
        rows.append({"label": label, "iit3_max_phi": "%.6f" % best, "iit3_state": best_state,
                     "iit3_per_state": " ".join(per_state)})
        if (k + 1) % 32 == 0:
            print("  %d/256 (%.0fs)" % (k + 1, time.time() - t0), flush=True)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out = os.path.join(HERE, "results", "iit3_phi.csv")
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote %s (%.0fs)" % (out, time.time() - t0))


if __name__ == "__main__":
    main()
