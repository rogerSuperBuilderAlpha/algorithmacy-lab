"""PyPhi's full system analysis of a threshold hub against the prediction made from link values alone.

Run from the repo root: python org_frontier/studies/system_phi_from_links/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.system_phi_from_links.laws import cells, cut_matrices  # noqa: E402
from org_frontier.studies.system_phi_from_links.posthoc import predict_tol  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())


def bits(mat):
    return "".join(str(int(v)) for v in np.asarray(mat).astype(int).ravel())


def build(m, k, p, q):
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    return pyphi.Subsystem(net, (1,) * n, tuple(range(n)))


def enumerate_cuts(sub):
    n = len(sub.node_indices)
    return [bits(pt.cut_matrix(n)) for pt in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)]


def run_cell(cell):
    m, k, p, q = cell
    n = m + 1
    sub = build(m, k, p, q)
    order = enumerate_cuts(sub)
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    reported = bits(part.cut_matrix(n)) if part is not None and hasattr(part, "cut_matrix") else None
    cph = getattr(getattr(sia, "cause", None), "phi", None)
    eph = getattr(getattr(sia, "effect", None), "phi", None)
    return dict(m=m, k=k, p=p, q=q, phi=float(sia.phi), normalized_phi=float(sia.normalized_phi), cause=None if cph is None else float(cph),
                effect=None if eph is None else float(eph), reported=reported, reasons=[r.name for r in (getattr(sia, "reasons", None) or [])],
                n_cuts=len(order), order=order)


def score(rows, PRED, post=False):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    seen = {}
    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        n = m + 1
        pr = PRED["cells"][f"{m},{k},{p},{q}"]
        lab = f"m={m} k={k} p={p} q={q}"
        rec("H1", abs(r["phi"] - pr["phi"]) <= 1e-6, lab + f" obs={r['phi']:.6f} pred={pr['phi']:.6f}")
        rec("H2", abs(r["normalized_phi"] - pr["score"]) <= 1e-9, lab + f" obs={r['normalized_phi']:.9f} pred={pr['score']:.9f}")
        if r["reported"] is None:
            sc.setdefault("H3_not_testable", 0)
            sc["H3_not_testable"] += 1
        else:
            rec("H3", r["reported"] in set(pr["tied"]), lab + " reported cut not in predicted tie set")
        tied = pr["tied"]
        if k == m:
            rec("H4", r["cause"] is not None and abs(r["cause"] - pr["cause"]) <= 1e-6 and abs(r["effect"] - pr["effect"]) <= 1e-6
                and ((q == 0.10 and pr["cause"] < pr["effect"]) or (q == 0.35 and pr["effect"] < pr["cause"])),
                lab + f" cause obs={r['cause']} pred={pr['cause']} effect obs={r['effect']} pred={pr['effect']}")
            if r["reported"] is not None:
                b = r["reported"]
                e = sum(1 for j in range(1, n) if b[j] == "1")
                s = sum(1 for j in range(1, n) if b[j * n] == "1")
                want = (0, m) if q == 0.10 else ((1, 0) if m == 3 else (4, 0))
                if post:
                    want = tuple(pr["es_tied"][0])
                rec("H5", (e, s) == want and sum(int(c) for c in b) == pr["N"], lab + f" obs (e,s)=({e},{s}) N={sum(int(c) for c in b)} want={want} N={pr['N']}")
        seen.setdefault(n, set()).update(r["order"])
        if len(tied) > 1 and r["reported"] is not None:
            first = next(b for b in r["order"] if b in set(tied))
            rec("H7", r["reported"] == first, lab + " reported is not the first tied cut in PyPhi order")
    for n, nn in ((4, 150), (5, 1061)):
        orders = [r["order"] for r in rows if r["m"] + 1 == n]
        if orders:
            ok = len(set(orders[0])) == nn and len(orders[0]) == nn and all(o == orders[0] for o in orders)
            rec("H6", ok, f"n={n} count={len(set(orders[0]))} expected={nn}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 3, 0.07, 0.10), (3, 2, 0.07, 0.10)]:
            r = run_cell(cell)
            pr = PRED["cells"][",".join(map(str, cell))]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} phi obs={r['phi']:.6f} pred={pr['phi']:.6f} score obs={r['normalized_phi']:.6f} pred={pr['score']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    sc, miss = score(rows, PRED)
    mats = {n_: cut_matrices(n_) for n_ in (4, 5)}
    post = {"cells": {f"{m},{k},{p},{q}": predict_tol(m, k, p, q, mats[m + 1]) for (m, k, p, q) in cs}}
    sc2, miss2 = score(rows, post, post=True)
    for h in sorted(sc):
        print(f"{h}: {sc[h]}" if not isinstance(sc[h], list) else f"{h}: {sc[h][0]}/{sc[h][1]}")
        for lab in miss.get(h, [])[:8]:
            print("   miss:", lab)
    print("POST-HOC (corrected tie rule, same PyPhi results):")
    for h in sorted(sc2):
        print(f"{h}: {sc2[h]}" if not isinstance(sc2[h], list) else f"{h}: {sc2[h][0]}/{sc2[h][1]}")
        for lab in miss2.get(h, [])[:8]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        slim = [{k_: v for k_, v in r.items() if k_ != "order"} for r in rows]
        orders = {str(r["m"] + 1): r["order"] for r in rows}
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, posthoc_scores=sc2, posthoc_misses=miss2, rows=slim, cut_order=orders), separators=(",", ":")))


if __name__ == "__main__":
    main()
