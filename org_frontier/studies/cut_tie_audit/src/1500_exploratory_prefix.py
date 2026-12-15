"""Exploratory (post hoc, after H1-H5 were scored): PyPhi stops the cut search at the first falsy SIA (shortcircuit_func=utils.is_falsy; SIA.__bool__ is phi > 0, so phi <= 0 stops it).
Rule tested: Phi(T) = phi of the best (normalized, -phi) cut among the cuts enumerated up to and including the first cut with phi <= 0 (SIA.__bool__ is phi > 0), all cuts if none.
Run on the 12 set-E tables, 4 states, eta 0.45 (48 systems), with the connectivity short circuit off."""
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


def one(task):
    d, st = task
    n = d["n"]
    key = f"prefix_{d['name']}_{S.fmt(st)}"
    return S.cached(key, lambda: run(d, st))


def run(d, st):
    n = d["n"]
    net, cm = S.net_for(tuple(d["table"]), n, 0.45)
    sub = pyphi.Subsystem(net, st, nodes=tuple(range(n + 1)))
    orig = connectivity.is_strong
    connectivity.is_strong = lambda *a, **k: True
    try:
        ss = new_big_phi.system_intrinsic_information(sub)
        best, best_key, first_zero, count, order_neg = None, (float("inf"), float("-inf")), None, 0, None
        allbest, allkey = None, (float("inf"), float("-inf"))
        for i, p in enumerate(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI")):
            s = new_big_phi.evaluate_partition(p, sub, ss)
            k = (s.normalized_phi, -s.phi)
            if first_zero is None:
                if k < best_key:
                    best_key, best = k, s.phi
                if not s.phi > 0:
                    first_zero = i
            if k < allkey:
                allkey, allbest = k, s.phi
            if order_neg is None and s.phi < -1e-9:
                order_neg = i
            count += 1
    finally:
        connectivity.is_strong = orig
    return dict(prefix_phi=float(best), all_cuts_phi=float(allbest), first_zero_index=first_zero, first_negative_index=order_neg, n_cuts=count)


if __name__ == "__main__":
    tasks = [(d, st) for d in E for st in S.states(d["n"])]
    with Pool(2) as pool:
        res = pool.map(one, tasks, chunksize=2)
    res4 = json.loads((HERE / "results" / "results.json").read_text())
    obs = {(r["name"], r["state"]): r["phi"] for r in res4["full"] + res4["full_other_states"] if not r.get("skipped") and r["eta"] == 0.45 and r["name"] in {d["name"] for d in E}}
    ok_prefix = ok_all = 0
    rows = []
    for (d, st), r in zip(tasks, res):
        o = obs[(d["name"], S.fmt(st))]
        a = abs(o - r["prefix_phi"]) < 1e-9
        b = abs(o - r["all_cuts_phi"]) < 1e-9
        ok_prefix += a
        ok_all += b
        rows.append(dict(name=d["name"], state=S.fmt(st), observed=o, prefix_phi=r["prefix_phi"], all_cuts_phi=r["all_cuts_phi"], first_zero_index=r["first_zero_index"],
                         first_negative_index=r["first_negative_index"], match_prefix=bool(a), match_all=bool(b)))
    print(f"observed Phi(T) equals the prefix rule (stop at first cut with phi <= 0) in {ok_prefix} of {len(rows)}; equals the minimum over ALL cuts in {ok_all} of {len(rows)}", flush=True)
    for r in rows:
        if not (r["match_prefix"] and r["match_all"]):
            print("  ", r, flush=True)
    json.dump(rows, open(HERE / "results" / "exploratory_prefix.json", "w"), indent=1)
