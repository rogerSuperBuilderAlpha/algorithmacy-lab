"""Do commit noise and people noise compose in a parity hub? A product formula, tested.

Run from the repo root: python org_frontier/studies/two_noises_parity_hub/run.py [--quick] [--write] [--jobs N]
Hypotheses: hypotheses.md (commit e32ef430, the first commit of the study branch), before this ran.
"""
import argparse
import json
import math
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
from pyphi import new_big_phi  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.hub_placements.run import F, g, par_repair  # noqa: E402
from org_frontier.studies.parity_vs_conjunctive_noise.analyze_families import parity_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-6
PS = (0.05, 0.10, 0.20)
QS = (0.05, 0.10, 0.20, 0.30, 0.45)
CROSS = ((3, 0.262893, "P"), (3, 0.322893, "H"), (4, 0.340039, "P"), (4, 0.400039, "H"))


def cut_P(n):
    c = np.zeros((n, n), dtype=int)
    c[1:, :] = 1
    np.fill_diagonal(c, 0)
    return c


def cut_H(n):
    c = np.zeros((n, n), dtype=int)
    c[0, 1:] = 1
    c[1:, 1:] = 1
    np.fill_diagonal(c, 0)
    return c


def cells(quick):
    if quick:
        return [(3, 0.10, 0.20), (4, 0.05, 0.30)]
    out = [(n, p, q) for n in (3, 4, 5) for p in PS for q in QS]
    out += [(6, 0.10, 0.10), (6, 0.10, 0.30)]
    out += [(n, p, q) for n, q, _ in CROSS for p in (0.10, 0.20)]
    seen, uniq = set(), []
    for c in out:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    return uniq


def tpm_both(n, p, q):
    rules = parity_hub(n)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])  # people copy the hub; each copy flips with q
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])     # the hub's own output flips with p
    return t, rules


def run_cell(cell):
    n, p, q = cell
    t, rules = tpm_both(n, p, q)
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(t, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sia = new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(n))))
    return dict(n=n, p=p, q=q, cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi),
                eff_cut=np.asarray(sia.effect.partition.cut_matrix(n)).astype(int).tolist())


def pred(n, p, q):
    e, h = par_repair(n, q)  # people-noise effect and cause/system value
    return g(p) * e, g(p) * h, 2.0 ** (2 - n) * g(p), h


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    cross = {(n, q): w for n, q, w in CROSS}
    for r in rows:
        n, p, q = r["n"], r["p"], r["q"]
        pe, ph, commit_only, people_only = pred(n, p, q)
        lab = f"n={n} p={p} q={q}"
        if (n, q) in cross:
            want = cut_P(n) if cross[(n, q)] == "P" else cut_H(n)
            rec("H3", r["eff_cut"] == want.tolist(), lab + f" effect={r['effect']:.6f}")
            continue
        rec("H1", abs(r["effect"] - pe) <= TOL, f"{lab} effect={r['effect']:.6f} pred={pe:.6f} ratio={r['effect'] / pe:.6f}")
        ok2 = abs(r["cause"] - ph) <= TOL and abs(r["system"] - ph) <= TOL
        rec("H2", ok2, f"{lab} system={r['system']:.6f} pred={ph:.6f} ratio={r['system'] / ph:.6f}")
        rec("H4", r["system"] < commit_only and r["system"] < people_only, f"{lab} system={r['system']:.6f}")
    # post-hoc, descriptive (found after the scoring above, not pre-registered)
    for r in rows:
        n, p, q = r["n"], r["p"], r["q"]
        m = n - 1
        a = (1 - q) ** m
        e = min(g(p) * a, (1 - p) * F(m, q))
        c = 2.0 ** (2 - n) * e / (a + q ** m)
        ok = abs(r["effect"] - e) <= TOL and abs(r["cause"] - c) <= TOL and abs(r["system"] - c) <= TOL
        rec("P2_posthoc_fit", ok, f"n={n} p={p} q={q}")
        if (n, q) not in cross:
            above = q > 1 - 2 ** (1 / m - 1)
            pe, ph, _, _ = pred(n, p, q)
            held = abs(r["effect"] - pe) <= TOL
            rec("P1_posthoc_product_holds_exactly_below_the_no_commit_crossing", held != above, f"n={n} p={p} q={q}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--rescore", action="store_true")
    args = ap.parse_args()
    if args.rescore:
        rows = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
    elif args.quick:
        rows = [run_cell(c) for c in cells(True)]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, cells(False)))
    for r in rows:
        pe, ph, _, _ = pred(r["n"], r["p"], r["q"])
        print(f"n={r['n']} p={r['p']} q={r['q']} effect={r['effect']:.6f} (pred {pe:.6f}) system={r['system']:.6f} (pred {ph:.6f})")
    if args.quick:
        return
    sc, miss = score(rows)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m_ in miss.get(h, [])[:12]:
            print("   miss", m_)
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()},
            misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
