"""Which named cut gives each branch of the parity hub's people-noise repair min(a, F)?

Run from the repo root: python org_frontier/studies/which_cut_wins/run.py [--quick] [--write]
Hypotheses are in hypotheses.md (commit b7218a95 on the study branch, before this ran).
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

from org_frontier.classifier.classifier import cm_from_rules  # noqa: E402
from org_frontier.studies.hub_placements.run import F, build, qstar  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-6
OFFS = (-0.06, -0.01, 0.01, 0.06)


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
        return [(3, round(qstar(2) - 0.06, 6)), (3, round(qstar(2) + 0.06, 6))]
    out = [(n, round(qstar(n - 1) + o, 6)) for n in (3, 4, 5, 6) for o in OFFS]
    out += [(7, round(qstar(6) - 0.01, 6)), (7, round(qstar(6) + 0.01, 6))]
    out.append((3, round(qstar(2), 6)))
    return out


def run_cell(cell):
    n, q = cell
    tpm, rules = build("parity", "people", n, q)
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(tpm, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    out = dict(n=n, q=q, effect=float(sia.effect.phi), cause=float(sia.cause.phi), system=float(sia.phi))
    out["eff_cut"] = np.asarray(sia.effect.partition.cut_matrix(n)).astype(int).tolist() if hasattr(sia.effect, "partition") else None
    out["sia_cut"] = np.asarray(sia.partition.cut_matrix(n)).astype(int).tolist()
    out["cause_cut"] = np.asarray(sia.cause.partition.cut_matrix(n)).astype(int).tolist() if hasattr(sia.cause, "partition") else None
    labels = tuple(f"n{i}" for i in range(n))
    for name, mat in (("P", cut_P(n)), ("H", cut_H(n))):
        part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
        iv = new_big_phi.integration_value(Direction.EFFECT, sub, part, st)
        out[f"val_{name}"] = float(iv.phi)
        out[f"norm_{name}"] = float(new_big_phi.normalization_factor(part))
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

    for r in rows:
        n, q = r["n"], r["q"]
        m = n - 1
        a, f = (1 - q) ** m, F(m, q)
        P, H = cut_P(n).tolist(), cut_H(n).tolist()
        if n == 3 and abs(q - qstar(2)) < 1e-6:
            rec("H6", abs(r["effect"] - a) <= TOL and abs(r["effect"] - f) <= TOL and r["sia_cut"] in (P, H),
                f"n=3 q={q} effect={r['effect']:.6f} a={a:.6f} F={f:.6f}")
            continue
        low = q < qstar(m)
        want = P if low else H
        if n <= 6:
            rec("H1", r["eff_cut"] == want or r["sia_cut"] == want, f"n={n} q={q} effect_cut={r['eff_cut']}")
            rec("H2", abs(r["val_P"] - a) <= TOL, f"P n={n} q={q} val={r['val_P']:.6f} a={a:.6f}")
            rec("H2", abs(r["val_H"] - f) <= TOL, f"H n={n} q={q} val={r['val_H']:.6f} F={f:.6f}")
            rec("H3", abs(r["norm_P"] - r["norm_H"]) <= 1e-12, f"n={n} q={q} {r['norm_P']} {r['norm_H']}")
        else:
            rec("H4", r["eff_cut"] == want or r["sia_cut"] == want, f"cut n={n} q={q}")
            rec("H4", abs(r["val_P"] - a) <= TOL, f"P n={n} q={q} val={r['val_P']:.6f}")
            rec("H4", abs(r["val_H"] - f) <= TOL, f"H n={n} q={q} val={r['val_H']:.6f}")
        rec("H5", r["cause_cut"] == r["eff_cut"] == r["sia_cut"], f"n={n} q={q}")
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
        print(f"n={r['n']} q={r['q']} effect={r['effect']:.6f} valP={r['val_P']:.6f} valH={r['val_H']:.6f} "
              f"a={(1 - r['q']) ** (r['n'] - 1):.6f} F={F(r['n'] - 1, r['q']):.6f} normP={r['norm_P']} normH={r['norm_H']}")
    if args.quick:
        return
    sc, miss = score(rows)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m_ in miss.get(h, []):
            print("   miss", m_)
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()},
            misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
