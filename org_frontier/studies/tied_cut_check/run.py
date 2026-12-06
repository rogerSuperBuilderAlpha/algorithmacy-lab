"""Is "person 1's links" the unique cheapest cut for a spare-voter hub, or the first of many tied cuts?

Run from the repo root: python org_frontier/studies/tied_cut_check/run.py [--quick] [--write] [--jobs N]
Hypotheses: hypotheses.md (commit bfc2b40f, the first commit on the study branch), before this ran.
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
from pyphi.new_big_phi import evaluate_partition  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
ZERO, TIE = 1e-9, 1e-12
PS, QS = (0.07, 0.20), (0.10, 0.25)
SPARE = [(3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (5, 4)]
CTRL = [(3, 3), (4, 4), (5, 5)]
ANY = [(3, 1), (5, 1)]


def cells():
    return [(m, k, p, q) for rules in (SPARE, CTRL, ANY) for (m, k) in rules for p in PS for q in QS]


def person_cut(n, j):
    c = np.zeros((n, n), dtype=int)
    c[j, :] = 1
    c[j, j] = 0
    return c


def run_cell(cell):
    m, k, p, q = cell
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(t, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    reported = sia.cause.partition.cut_matrix(n).astype(int)
    parts = list(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE))
    recs = []
    for idx, part in enumerate(parts):
        ev = evaluate_partition(part, sub, st)
        cmx = part.cut_matrix(n).astype(int)
        recs.append(dict(i=idx, cause=float(ev.cause.phi), effect=float(ev.effect.phi), phi=float(ev.phi),
                         nphi=float(ev.normalized_phi), cut=[[int(a), int(b)] for a, b in zip(*np.nonzero(cmx))]))
    best = min((r["nphi"], -r["phi"]) for r in recs)
    for r in recs:
        r["tied"] = bool(abs(r["nphi"] - best[0]) <= TIE and abs(-r["phi"] - best[1]) <= TIE)
    edges = lambda c: sorted([int(a), int(b)] for a, b in zip(*np.nonzero(c)))  # noqa: E731
    pcuts = [edges(person_cut(n, j)) for j in (1, 2, m)]
    mincause = min(r["cause"] for r in recs)
    nmin = min(r["nphi"] for r in recs)
    # keep the file small: tied, near-tied, person-cut and smallest-cause partitions only
    keep = [r for r in recs if r["tied"] or abs(r["nphi"] - nmin) <= 1e-12 or sorted(r["cut"]) in pcuts or r["cause"] == mincause]
    n_all = len(recs)
    recs = keep
    out = dict(m=m, k=k, p=p, q=q, n_partitions=n_all, min_cause=mincause, reported_cause=float(sia.cause.phi), reported_effect=float(sia.effect.phi),
               system=float(sia.phi), reported_cut=edges(reported), partitions=recs)
    for j in (1, 2, m):
        out[f"person{j}_cut"] = edges(person_cut(n, j))
    return out


def by_cut(r, edges):
    for x in r["partitions"]:
        if sorted(x["cut"]) == sorted(edges):
            return x
    return None


def score(rows):
    sc, miss, by_rule = {}, {}, {}

    def rec(h, ok, lab, rule):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        br = by_rule.setdefault(h, {}).setdefault(f"{rule[0]}-of-{rule[1]}", [0, 0])
        br[1] += 1
        if ok:
            sc[h][0] += 1
            br[0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    ties_per_rule = {}
    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        rule, lab = (m, k), f"m={m} k={k} p={p} q={q}"
        T = [x for x in r["partitions"] if x["tied"]]
        kind = "S" if (k < m and k >= 2) else ("C" if k == m else "A")
        if kind == "S":
            ties_per_rule.setdefault(rule, set()).add(len(T))
            rec("H1a", len(T) >= 2, lab + f" ties={len(T)}", rule)
            cvals = sorted({round(x["cause"], 9) for x in T})
            rec("H2", len(cvals) >= 2, lab + f" distinct_cause_among_ties={len(cvals)}", rule)
            mn = min(x["cause"] for x in r["partitions"])
            rec("H3", mn <= ZERO and r["reported_cause"] > ZERO, lab + f" min_cause={mn:.6f} reported={r['reported_cause']:.6f}", rule)
            c1, c2, cm_ = by_cut(r, r["person1_cut"]), by_cut(r, r[f"person2_cut"]), by_cut(r, r[f"person{m}_cut"])
            ok2 = bool(c1 and c2 and c2["tied"] and abs(c1["cause"] - c2["cause"]) <= ZERO)
            okm = bool(c1 and cm_ and cm_["tied"] and abs(c1["cause"] - cm_["cause"]) > ZERO)
            rec("H6a", ok2, lab, rule)
            rec("H6b", okm, lab, rule)
        elif kind == "C":
            rec("H4", len(T) == 1 and r["system"] > ZERO, lab + f" ties={len(T)} system={r['system']:.6f}", rule)
        else:
            rec("H5", len(T) >= 2 and all(x["cause"] <= ZERO for x in T), lab + f" ties={len(T)}", rule)
    for rule, s in ties_per_rule.items():
        rec("H1b", len(s) == 1, f"rule={rule} tie_counts={sorted(s)}", rule)
    return sc, miss, by_rule


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 2, 0.07, 0.10), (3, 3, 0.07, 0.10)]:
            r = run_cell(cell)
            ties = [x for x in r["partitions"] if x["tied"]]
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} partitions={r['n_partitions']} tied={len(ties)} "
                  f"reported_cause={r['reported_cause']:.6f} min_cause={min(x['cause'] for x in r['partitions']):.6f} system={r['system']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    sc, miss, by_rule = score(rows)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}")
        print("   by rule:", {k: f"{v[0]}/{v[1]}" for k, v in by_rule[h].items()})
        for lab in miss.get(h, [])[:6]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, by_rule=by_rule, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
