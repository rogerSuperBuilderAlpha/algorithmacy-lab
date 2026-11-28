"""Two kinds of noise on the conjunctive ("all yes") hub: a cut-value prediction derived from the parity result.

Run from the repo root: python org_frontier/studies/two_noises_conjunctive/run.py [--quick] [--write] [--jobs N]
Hypotheses: hypotheses.md (commit 7786c24a, the first commit on the study branch), before this ran.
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
from pyphi.direction import Direction  # noqa: E402
from pyphi.models.cuts import GeneralSetPartition  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.parity_vs_conjunctive_noise.analyze_families import conjunctive_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-6
PS = (0.05, 0.10, 0.20)
QS = (0.02, 0.05, 0.10, 0.20, 0.30)


def h0(p, m):
    return 2.0 ** (-m) * (1 - 2 * p) + p


def qstar(p, m):
    return 1 - ((1 - p) / h0(p, m)) ** (1 / m) / 2


def vals(n, p, q):
    m = n - 1
    a = (1 - q) ** m
    vp = (1 - p) * a * math.log2((1 - p) / h0(p, m))
    vh = (1 - p) * a * math.log2(a * 2 ** m)
    return vp, vh


def cross_cells():
    out = []
    for n in (3, 4, 5):
        for p in (0.10, 0.20):
            qs = qstar(p, n - 1)
            out += [(n, p, round(qs - 0.01, 6)), (n, p, round(qs + 0.01, 6))]
    return out


def cells(quick):
    if quick:
        return [(3, 0.10, 0.10), (3, 0.10, 0.20)]
    return list(dict.fromkeys([(n, p, q) for n in (3, 4, 5) for p in PS for q in QS] + cross_cells()))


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


def tpm_both(n, p, q):
    rules = conjunctive_hub(n)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    return t, rules


def run_cell(cell):
    n, p, q = cell
    t, rules = tpm_both(n, p, q)
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(t, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    out = dict(n=n, p=p, q=q, cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi),
               eff_cut=np.asarray(sia.effect.partition.cut_matrix(n)).astype(int).tolist(),
               state=[int(x) for x in st[Direction.EFFECT].state])
    if (n, p, q) in cross_cells():
        for nm, mat in (("P", cut_P(n)), ("H", cut_H(n))):
            part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
            out[f"val_{nm}"] = float(new_big_phi.integration_value(Direction.EFFECT, sub, part, st).phi)
    return out


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    cross = set(cross_cells())
    for r in rows:
        n, p, q = r["n"], r["p"], r["q"]
        m = n - 1
        vp, vh = vals(n, p, q)
        pred = min(vp, vh)
        lab = f"n={n} p={p} q={q}"
        if (n, p, q) in cross:
            rec("H4", abs(r["effect"] - pred) <= TOL, f"{lab} effect={r['effect']:.6f} pred={pred:.6f}")
            below = q < qstar(p, m)
            want = (cut_P(n) if below else cut_H(n)).tolist()
            rec("H2", r["eff_cut"] == want, f"{lab} predicted cut {'P' if below else 'H'}")
            rec("H3", abs(r["val_P"] - vp) <= TOL, f"P {lab} val={r['val_P']:.6f} pred={vp:.6f}")
            rec("H3", abs(r["val_H"] - vh) <= TOL, f"H {lab} val={r['val_H']:.6f} pred={vh:.6f}")
        else:
            rec("H1", abs(r["effect"] - pred) <= TOL, f"{lab} effect={r['effect']:.6f} pred={pred:.6f}")
        rec("H5", r["state"] == [1] * n, f"{lab} state={r['state']}")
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
        vp, vh = vals(r["n"], r["p"], r["q"])
        print(f"n={r['n']} p={r['p']} q={r['q']} effect={r['effect']:.6f} (pred {min(vp, vh):.6f}) system={r['system']:.6f}")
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
