"""Shapley pivotality at five nodes (O02). Hypotheses: hypotheses.md (commit ceadb6f3).

Run (two workers, each takes every other form; same seeded draw):
    python org_frontier/studies/shapley_n5_hub/run.py 0 2
    python org_frontier/studies/shapley_n5_hub/run.py 1 2
Writes results/nodes_<worker>.csv. Uses the Shapley thread's harness unchanged.
"""
import csv
import os
import random
import sys
import time

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.threads.shapley_membership.shapley_membership import predictors

N_FORMS = 150
SEED = 13
LABELS = ("P1", "P2", "S", "P3", "P4")  # S is node 2
ONE_INPUT = [(0, 0), (0, 1), (1, 0), (1, 1)]  # constant 0, copy, negate, constant 1
HERE = os.path.dirname(os.path.abspath(__file__))


def draw_forms():
    rng = random.Random(SEED)
    forms = []
    for _ in range(N_FORMS):
        pf = [rng.choice(ONE_INPUT) for _ in range(4)]
        g = tuple(rng.randint(0, 1) for _ in range(16))
        forms.append((pf, g))
    return forms


def rules_of(pf, g):
    return [lambda x, t=pf[0]: t[x[2]], lambda x, t=pf[1]: t[x[2]],
            lambda x, g=g: g[x[0] | (x[1] << 1) | (x[3] << 2) | (x[4] << 3)],
            lambda x, t=pf[2]: t[x[2]], lambda x, t=pf[3]: t[x[2]]]


def main():
    w, nw = int(sys.argv[1]), int(sys.argv[2])
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out = os.path.join(HERE, "results", f"nodes_{w}.csv")
    t0 = time.time()
    with open(out, "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["form", "node", "party_fn", "mediator_tt", "shapley", "grand_marginal",
                     "best_marginal", "influence", "in_core"])
        for k, (pf, g) in enumerate(draw_forms()):
            if k % nw != w:
                continue
            rows = predictors(rules_of(pf, g), LABELS)
            for i, (sh, gr, be, inf, inc) in enumerate(rows):
                pfn = "" if i == 2 else "".join(map(str, pf[[0, 1, None, 2, 3][i]]))
                wr.writerow([k, LABELS[i], pfn, "".join(map(str, g)), f"{sh:.6f}", f"{gr:.6f}",
                             f"{be:.6f}", f"{inf:.6f}", inc])
            fh.flush()
    print(f"worker {w}/{nw}: done -> {out} ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
