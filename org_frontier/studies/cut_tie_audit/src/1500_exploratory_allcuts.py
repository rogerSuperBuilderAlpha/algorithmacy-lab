"""Exploratory (post hoc): the true minimum over ALL cuts versus what PyPhi reports (it stops at the first cut with phi <= 0).
For the 12 set-E tables, 4 states, eta 0.45, connectivity short circuit off, dummy table T (n+1 nodes) and its dummy-deleted table R (n nodes).
For each system: the PyPhi-style prefix result (best cut among those enumerated up to the first cut with phi <= 0), the minimum over all cuts, and the cut attaining it."""
import json, sys
import numpy as np
from pathlib import Path
from multiprocessing import Pool
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import pyphi
from pyphi import connectivity, new_big_phi
from pyphi.partition import system_partitions
from org_frontier.studies.dummy_min_cut import study as S

HERE = Path(__file__).parent
E = json.loads((HERE / "fresh_sets.json").read_text())["E"]


def scan(table, n, st):
    net, cm = S.net_for(tuple(table), n, 0.45)
    sub = pyphi.Subsystem(net, st, nodes=tuple(range(n + 1)))
    orig = connectivity.is_strong
    connectivity.is_strong = lambda *a, **k: True
    try:
        ss = new_big_phi.system_intrinsic_information(sub)
        stopped, pbest, pkey = False, None, (float("inf"), float("-inf"))
        abest, akey, acut = None, (float("inf"), float("-inf")), None
        nneg = nzero = 0
        for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
            s = new_big_phi.evaluate_partition(p, sub, ss)
            k = (s.normalized_phi, -s.phi)
            nneg += s.phi < -1e-9
            nzero += abs(s.phi) <= 1e-9
            if not stopped:
                if k < pkey:
                    pkey, pbest = k, s.phi
                if not s.phi > 0:
                    stopped = True
            if k < akey:
                akey, abest = k, s.phi
                cmat = np.asarray(p.cut_matrix(n + 1))
                acut = [[int(i), int(j)] for i, j in zip(*np.nonzero(cmat))]
    finally:
        connectivity.is_strong = orig
    return dict(prefix_phi=float(pbest), all_phi=float(abest), all_cut=acut, n_negative_cuts=int(nneg), n_zero_cuts=int(nzero))


def one(task):
    d, st, red = task
    n, table = (d["m"], d["red"]) if red else (d["n"], d["table"])
    return S.cached(f"scan_{d['name']}_{'R' if red else 'T'}_{S.fmt(st)}", lambda: scan(table, n, st))


if __name__ == "__main__":
    tasks = []
    for d in E:
        for st in S.states(d["n"]):
            tasks.append((d, st, False))
            tasks.append((d, (st[0],) + st[1:][: d["m"]], True))
    with Pool(2) as pool:
        res = pool.map(one, tasks, chunksize=2)
    rows = []
    for i in range(0, len(tasks), 2):
        (d, st, _), T, R = tasks[i], res[i], res[i + 1]
        n = d["n"]
        rows.append(dict(name=d["name"], state=S.fmt(st), T=T, R=R))
    a = sum(abs(r["T"]["prefix_phi"] - min(0, r["R"]["prefix_phi"])) < 1e-9 for r in rows)
    b = sum(abs(r["T"]["all_phi"] - min(0, r["R"]["all_phi"])) < 1e-9 for r in rows)
    neg = [r for r in rows if r["T"]["all_phi"] < -1e-9]
    toS = lambda r: sorted(set(j for i, j in r["T"]["all_cut"])) == [0] and sorted(i for i, j in r["T"]["all_cut"]) == [x for x in range(1, E[0]["n"] + 1)]
    allvoters = sum(1 for r in neg if all(j == 0 for i, j in r["T"]["all_cut"]) and len(r["T"]["all_cut"]) == next(d["n"] for d in E if d["name"] == r["name"]))
    print(f"prefix rule: Phi(T) = min(0, Phi(R)) in {a} of {len(rows)}", flush=True)
    print(f"minimum over all cuts: min_T = min(0, min_R) in {b} of {len(rows)}", flush=True)
    print(f"systems where the all-cuts minimum of T is negative: {len(neg)}; attained by the cut voters->S with every voter sending to S: {allvoters}", flush=True)
    for r in rows:
        if abs(r["T"]["all_phi"] - min(0, r["R"]["all_phi"])) >= 1e-9:
            print("  all-cuts mismatch", r["name"], r["state"], r["T"]["all_phi"], r["R"]["all_phi"], r["T"]["all_cut"], flush=True)
    json.dump(rows, open(HERE / "results" / "exploratory_allcuts.json", "w"), indent=1)
