"""Prospective test of the fitted two-noise repair for the parity hub.

Run from the repo root: python org_frontier/studies/two_noises_repair/run.py [--quick] [--write] [--jobs N]
Hypotheses: hypotheses.md (pre-registered before this ran; commit 3291f5e9, the first commit on the study branch).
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
from org_frontier.studies.hub_placements.run import F, g  # noqa: E402
from org_frontier.studies.parity_vs_conjunctive_noise.analyze_families import parity_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-6
PS = (0.02, 0.15, 0.30, 0.40)
QS = (0.10, 0.25, 0.35, 0.45)
EXTRA = ((6, 0.15, 0.35), (6, 0.30, 0.45), (7, 0.15, 0.40))


def qstar(p, m):
    return 1 - (2 * (1 - p)) ** (1 / m) / 2


def cross_cells():
    out = []
    for n in (3, 4, 5):
        for p in (0.15, 0.30):
            qs = qstar(p, n - 1)
            out += [(n, p, round(qs - 0.01, 6)), (n, p, round(qs + 0.01, 6))]
    return out


def cells(quick):
    if quick:
        return [(3, 0.15, round(qstar(0.15, 2) - 0.01, 6)), (3, 0.15, round(qstar(0.15, 2) + 0.01, 6))]
    out = [(n, p, q) for n in (3, 4, 5) for p in PS for q in QS] + list(EXTRA) + cross_cells()
    return list(dict.fromkeys(out))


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
    rules = parity_hub(n)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    return t, rules


def candidate(n, p, q):
    m = n - 1
    a = (1 - q) ** m
    tp, th = g(p) * a, (1 - p) * F(m, q)
    e = min(tp, th)
    return e, 2.0 ** (2 - n) * e / (a + q ** m), tp, th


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
        e, c, tp, th = candidate(n, p, q)
        lab = f"n={n} p={p} q={q}"
        in_h12 = (n in (3, 4, 5) and p in PS and q in QS) or (n, p, q) in EXTRA
        if in_h12:
            rec("H1", abs(r["effect"] - e) <= TOL, f"{lab} effect={r['effect']:.6f} pred={e:.6f}")
            rec("H2", abs(r["cause"] - c) <= TOL and abs(r["system"] - c) <= TOL, f"{lab} system={r['system']:.6f} pred={c:.6f}")
        if (n, p, q) in cross:
            below = q < qstar(p, m)
            want = (cut_P(n) if below else cut_H(n)).tolist()
            rec("H3", r["eff_cut"] == want, f"{lab} cut={'P' if below else 'H'} predicted")
            rec("H4", abs(r["val_P"] - tp) <= TOL, f"P {lab} val={r['val_P']:.6f} pred={tp:.6f}")
            rec("H4", abs(r["val_H"] - th) <= TOL, f"H {lab} val={r['val_H']:.6f} pred={th:.6f}")
            ok5 = abs(r["effect"] - (tp if below else th)) <= TOL and ((tp < th - 1e-4) if below else (th < tp - 1e-4))
            rec("H5", ok5, f"{lab} effect={r['effect']:.6f} P={tp:.6f} H={th:.6f}")
            hub = 0 if m % 2 == 0 else 1  # parity of m ones: even m -> hub off, odd m -> hub on
            want_state = [hub] + [1] * m
            rec("H6", r["state"] == want_state, f"{lab} state={r['state']}")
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
        e, c, _, _ = candidate(r["n"], r["p"], r["q"])
        print(f"n={r['n']} p={r['p']} q={r['q']} effect={r['effect']:.6f} (pred {e:.6f}) system={r['system']:.6f} (pred {c:.6f})")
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
