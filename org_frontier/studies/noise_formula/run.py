"""Closed formula for the unanimous-state cause and effect numbers, both noise placements.

Run from the repo root: python org_frontier/studies/noise_formula/run.py [--quick] [--write] [--n6]
Hypotheses are fixed in hypotheses.md (commit acb88ba986c19f46900752ebe8c323083f62e486) before this ran.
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

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.unanimous_repertoires.run import analyze  # noqa: E402

HYPOTHESES_COMMIT = "acb88ba986c19f46900752ebe8c323083f62e486"
TOL = 1e-6
DUAL_TOL = 1e-9
RATES = (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45)
NS_ANY = (2, 3, 4, 5)
NS_ALL = (2, 3, 4)
PLACEMENTS = ("party", "mediator")


def info(n, r):
    """n * (1 + log2(1 - r)): the informativeness shared by every formula."""
    return n * (1 + math.log2(1 - r))


def F(n, r):
    return n * (1 - r) ** n * (1 + math.log2(1 - r))


def F2(n, r):
    a = (1 - r) ** n
    return a / (a + r ** n) * info(n, r)


def F8(n, r):
    p = 1 - (1 - r) ** n
    q = 1 - 2.0 ** (-n)
    if p <= 0:
        return float("nan")  # formula undefined at r = 0
    return p * math.log2(p / q)


def run_cell(cell):
    rule, n, placement, r = cell
    quota = 1 if rule == "any" else n
    state = (0,) * (n + 1) if rule == "any" else (1,) * (n + 1)
    x = analyze(f"{rule}{n}", n, quota, state, placement, r)
    x["rule"], x["n"] = rule, n
    x["parts"] = int(x["mip"].split(" parts")[0]) if x["mip"] else None
    return x


def cells(quick, n6):
    if quick:
        return [("any", 3, "party", 0.2), ("any", 3, "mediator", 0.4)]
    if n6:
        return [("any", 6, "party", 0.1), ("any", 6, "party", 0.3),
                ("any", 6, "mediator", 0.1), ("any", 6, "mediator", 0.3)]
    out = [("any", n, p, r) for n in NS_ANY for p in PLACEMENTS for r in RATES]
    out += [("all", n, p, r) for n in NS_ALL for p in PLACEMENTS for r in RATES]
    return out


def phis(x):
    c = x["cause"]["phi"] if x["cause"] else float("nan")
    e = x["effect"]["phi"] if x["effect"] else float("nan")
    return c, e


def show(x):
    c, e = phis(x)
    print(f"{x['rule']}{x['n']} {x['placement']:<8} r={x['r']:<5} parts={x['parts']} "
          f"cause={c:.6f} effect={e:.6f} F={F(x['n'], x['r']):.6f}")


def close(a, b, tol=TOL):
    return abs(a - b) <= tol


def score(by, n6_by):
    sc, miss = {}, {}

    def record(h, ok, label):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(label)

    for n in NS_ANY:
        for r in RATES:
            pc, pe = phis(by[("any", n, "party", r)])
            mc, me = phis(by[("any", n, "mediator", r)])
            lab = f"n={n} r={r}"
            record("H1", close(pe, F(n, r)), lab)
            record("H2", close(pc, F2(n, r)), lab)
            record("H3", close(mc, F(n, r)), lab)
            record("H4", close(mc, pe), lab)
            if r in (0.05, 0.1, 0.2):
                record("H6a", close(me, F(n, r)), lab)
            if r in (0.4, 0.45):
                record("H6b", me < F(n, r) - TOL, lab)
            m = by[("any", n, "mediator", r)]
            if r <= 0.2:
                record("H7a", m["parts"] == n + 1, lab + f" parts={m['parts']}")
            if r in (0.4, 0.45):
                record("H7b", m["parts"] == 2, lab + f" parts={m['parts']}")
            if m["parts"] == 2:
                record("H8", close(me, F8(n, r)), lab)
            if r == 0.0:
                for pl, v in (("party", min(pc, pe)), ("mediator", min(mc, me))):
                    record("H10", close(v, n), f"{pl} n={n}")
    # P1: post-hoc corollary of F, noticed after the main scoring (not pre-registered):
    # adding one party raises F exactly when r < 1/(n+1), leaves it unchanged at r = 1/(n+1), lowers it above.
    for n in (2, 3, 4):
        for r in RATES:
            d = phis(by[("any", n + 1, "party", r)])[1] - phis(by[("any", n, "party", r)])[1]
            edge = 1.0 / (n + 1)
            if abs(r - edge) < 1e-12:
                ok = abs(d) <= TOL
            elif r < edge:
                ok = d > TOL
            else:
                ok = d < -TOL
            record("P1_posthoc", ok, f"n={n}->{n + 1} r={r} diff={d:.6f}")
    for n in NS_ALL:
        for p in PLACEMENTS:
            for r in RATES:
                a, b = by[("any", n, p, r)], by[("all", n, p, r)]
                (ac, ae), (bc, be) = phis(a), phis(b)
                record("H5", close(ac, bc, DUAL_TOL) and close(ae, be, DUAL_TOL), f"n={n} {p} r={r}")
    for n, r in ((6, 0.1), (6, 0.3)):
        if ("any", n, "party", r) in n6_by:
            pc, pe = phis(n6_by[("any", n, "party", r)])
            mc, _ = phis(n6_by[("any", n, "mediator", r)])
            record("H9", close(pe, F(n, r)), f"party effect n={n} r={r}")
            record("H9", close(pc, F2(n, r)), f"party cause n={n} r={r}")
            record("H9", close(mc, F(n, r)), f"mediator cause n={n} r={r}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--n6", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    cs = cells(args.quick, args.n6)
    if args.quick or args.jobs == 1:
        rows = [run_cell(c) for c in cs]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    for x in rows:
        show(x)
    if args.quick:
        return
    out = Path(__file__).parent / "results"
    if args.n6:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results_n6.json").write_text(json.dumps(dict(
                pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, rows=rows), indent=1) + "\n")
        return
    by = {(x["rule"], x["n"], x["placement"], x["r"]): x for x in rows}
    n6_by = {}
    p6 = out / "results_n6.json"
    if p6.exists():
        n6_by = {(x["rule"], x["n"], x["placement"], x["r"]): x for x in json.loads(p6.read_text())["rows"]}
    sc, miss = score(by, n6_by)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m in miss.get(h, []):
            print(f"   miss {m}")
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, dual_tol=DUAL_TOL, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()}, misses=miss, rows=rows),
            indent=1) + "\n")


if __name__ == "__main__":
    main()
