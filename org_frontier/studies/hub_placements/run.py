"""Hubs with noise in three places (commit, people, reading): formulas tested on new cells.

Run from the repo root: python org_frontier/studies/hub_placements/run.py [--quick] [--write] [--jobs N]
Hypotheses are fixed in hypotheses.md (commit 4f2ab137e7db0788786605c4c0ba22272c466d8d) before this ran.
"""
import argparse
import itertools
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
from org_frontier.studies.parity_vs_conjunctive_noise.analyze_families import (  # noqa: E402
    conjunctive_hub, noisy_hub_tpm, parity_hub,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HYPOTHESES_COMMIT = "4f2ab137e7db0788786605c4c0ba22272c466d8d"
FOLLOWUP_COMMIT = "421f94245f4061b902acbd481a50df4879c81253"  # hypotheses_followup.md, before the follow-up cells
TOL = 1e-6
Q = (0.01, 0.05, 0.10, 0.20, 0.30, 0.45)
ORD_RATES = (0.05, 0.10, 0.20)
SIGN = ((2, 0.45, 1), (3, 0.30, 1), (3, 0.36, -1), (4, 0.24, 1), (4, 0.26, -1), (5, 0.19, 1), (5, 0.21, -1))


def g(p):
    return (1 - p) * (1 + math.log2(1 - p))


def peff(r, m):
    return (1 - (1 - 2 * r) ** m) / 2


def F(m, x):
    return m * (1 - x) ** m * (1 + math.log2(1 - x))


def conj_people_cause(m, q):
    a = (1 - q) ** m
    return a / (a + q ** m) * m * (1 + math.log2(1 - q))


def par_people_effect(m, q):
    return (1 - q) ** m


def par_people_cause(n, q):
    m = n - 1
    a = (1 - q) ** m
    return 2.0 ** (2 - n) * a / (a + q ** m)


def qstar(m):
    return 1 - 2 ** (1 / m - 1)


def par_repair(n, q):
    m = n - 1
    a = (1 - q) ** m
    e = min(a, F(m, q))
    return e, 2.0 ** (2 - n) * e / (a + q ** m)


BRANCH = ((3, 0.282893, "a"), (3, 0.302893, "F"), (4, 0.360039, "a"), (4, 0.380039, "F"),
          (5, 0.395396, "a"), (5, 0.415396, "F"), (6, 0.415651, "a"), (6, 0.435651, "F"))
FIRST = ((2, 0.23), (3, 0.23), (2, 0.26), (3, 0.26), (2, 0.40), (3, 0.40))
RATIO = ((3, 0.373, 0.838824), (4, 0.409, 0.722016), (5, 0.429, 0.664958))


def follow_cells():
    out = [("parity", "people", n, q) for n, q, _ in BRANCH] + [("parity", "people", n, q) for n, q in FIRST]
    for n, q, _ in RATIO:
        out += [("parity", "people", n, q), ("parity", "people", n + 1, q)]
    return out


def build(kind, place, n, x):
    """Return (tpm, rules) for a hub of n nodes with noise rate x in the given place."""
    rules = (conjunctive_hub if kind == "conj" else parity_hub)(n)
    clean = tpm_from_rules(rules, n=n)
    if place == "commit":
        return noisy_hub_tpm(rules, x), rules
    t = clean.copy()
    if place == "people":
        t[:, 1:] = (1 - x) * clean[:, 1:] + x * (1 - clean[:, 1:])
        return t, rules
    # reading: the hub applies its rule to what it read; each person's state is misread independently
    m = n - 1
    col = np.zeros(2 ** n)
    for s in range(2 ** n):
        cur = [(s >> i) & 1 for i in range(n)]
        tot = 0.0
        for e in itertools.product((0, 1), repeat=m):
            w = 1.0
            for ei in e:
                w *= x if ei else (1 - x)
            seen = cur[:]
            for i, ei in enumerate(e):
                seen[1 + i] ^= ei
            tot += w * rules[0](tuple(seen))
        col[s] = tot
    t[:, 0] = col
    return t, rules


def run_cell(cell):
    kind, place, n, x = cell
    tpm, rules = build(kind, place, n, x)
    out = dict(kind=kind, place=place, n=n, x=x)
    if place == "read" and kind == "parity":
        ref = noisy_hub_tpm(rules, peff(x, n - 1))
        out["table_diff"] = float(np.max(np.abs(tpm - ref)))
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(tpm, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sia = new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(n))))
    out.update(cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi))
    return out


def cells(quick):
    if quick:
        return [("parity", "people", 3, 0.1), ("parity", "read", 4, 0.2), ("conj", "people", 3, 0.1)]
    out = []
    for n in range(2, 7):
        for x in Q:
            out += [("parity", "people", n, x), ("parity", "read", n, x), ("conj", "people", n, x)]
    out += [("parity", "people", 7, 0.05), ("parity", "people", 7, 0.20), ("parity", "read", 7, 0.05),
            ("conj", "people", 7, 0.05)]
    for n in range(3, 7):
        for x in ORD_RATES:
            out += [("conj", "read", n, x), ("parity", "commit", n, x)]
    for n, x, _ in SIGN:  # cells for the H9 sign checks (the first run's grid omitted them)
        out += [("conj", "people", n, x), ("conj", "people", n + 1, x)]
    out += follow_cells()
    seen, uniq = set(), []
    for c in out:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    return uniq


def show(r):
    print(f"{r['kind']:<6} {r['place']:<6} n={r['n']} x={r['x']:<5} cause={r['cause']:.6f} "
          f"effect={r['effect']:.6f} system={r['system']:.6f}")


def score(by):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    for (kind, place, n, x), r in by.items():
        m = n - 1
        lab = f"{kind} {place} n={n} x={x}"
        if kind == "parity" and place == "read":
            rec("H1", r["table_diff"] <= 1e-12, lab + f" diff={r['table_diff']:.2e}")
            p = peff(x, m)
            ok = (abs(r["effect"] - g(p)) <= TOL and abs(r["cause"] - 2.0 ** (2 - n) * g(p)) <= TOL
                  and abs(r["system"] - 2.0 ** (2 - n) * g(p)) <= TOL)
            rec("H2", ok, lab)
        if kind == "parity" and place == "people" and (x in Q or (n == 7)):  # the pre-registered grid only
            rec("H3", abs(r["effect"] - par_people_effect(m, x)) <= TOL, lab)
            rec("H4", abs(r["cause"] - par_people_cause(n, x)) <= TOL and abs(r["system"] - r["cause"]) <= TOL, lab)
        if kind == "conj" and place == "people":
            ok = (abs(r["effect"] - F(m, x)) <= TOL and abs(r["cause"] - conj_people_cause(m, x)) <= TOL
                  and abs(r["system"] - F(m, x)) <= TOL)
            rec("H5", ok, lab)
    for n in range(3, 7):
        for x in ORD_RATES:
            a, b = by.get(("conj", "read", n, x)), by.get(("conj", "people", n, x))
            if a and b:
                rec("H6", abs(a["system"] - b["system"]) <= TOL, f"conj n={n} x={x} read={a['system']:.6f} people={b['system']:.6f}")
            pe, co, rd = (by.get(("parity", pl, n, x)) for pl in ("people", "commit", "read"))
            if pe and co and rd:
                rec("H7", pe["system"] > co["system"] > rd["system"],
                    f"parity n={n} x={x} people={pe['system']:.6f} commit={co['system']:.6f} read={rd['system']:.6f}")
    for n in range(2, 7):
        for x in Q:
            a, b = by.get(("parity", "people", n, x)), by.get(("parity", "people", n + 1, x))
            if a and b:
                ratio = b["system"] / a["system"]
                form = par_people_cause(n + 1, x) / par_people_cause(n, x)
                rec("H8", 0.5 < ratio < 0.61 and abs(ratio - form) <= 1e-9, f"parity n={n}->{n + 1} x={x} ratio={ratio:.6f}")
    for n, x, sign in SIGN:
        a, b = by.get(("conj", "people", n, x)), by.get(("conj", "people", n + 1, x))
        if a and b:
            rec("H9", (b["system"] - a["system"]) * sign > 0, f"conj {n}->{n + 1} x={x} diff={b['system'] - a['system']:.6f}")
    # follow-up hypotheses (hypotheses_followup.md)
    fc = follow_cells()
    for key in dict.fromkeys(fc):
        r = by.get(key)
        if r:
            n, x = key[2], key[3]
            e, c = par_repair(n, x)
            rec("H10", abs(r["effect"] - e) <= TOL and abs(r["cause"] - c) <= TOL and abs(r["system"] - c) <= TOL,
                f"parity people n={n} x={x} effect={r['effect']:.6f} (pred {e:.6f}) cause={r['cause']:.6f} (pred {c:.6f})")
    for n, x, branch in BRANCH:
        r = by.get(("parity", "people", n, x))
        if r:
            m = n - 1
            want = (1 - x) ** m if branch == "a" else F(m, x)
            other = F(m, x) if branch == "a" else (1 - x) ** m
            rec("H11", abs(r["effect"] - want) <= TOL and abs(r["effect"] - other) > 1e-4, f"n={n} x={x} branch={branch}")
    for x, sign in ((0.23, -1), (0.26, 1), (0.40, 1)):
        a, b = by.get(("parity", "people", 2, x)), by.get(("parity", "people", 3, x))
        if a and b:
            rec("H12", (b["system"] - a["system"]) * sign > 0, f"x={x} diff={b['system'] - a['system']:.6f}")
    for n, x, want in RATIO:
        a, b = by.get(("parity", "people", n, x)), by.get(("parity", "people", n + 1, x))
        if a and b:
            ratio = b["system"] / a["system"]
            rec("H13", abs(ratio - want) <= 1e-6 and ratio < 1, f"{n}->{n + 1} x={x} ratio={ratio:.6f} (pred {want})")
    # post-hoc, descriptive: the repair on the 32 cells that suggested it (fitted after seeing them)
    for (kind, place, n, x), r in by.items():
        if kind == "parity" and place == "people" and (n, x) not in {(k[2], k[3]) for k in fc}:
            e, c = par_repair(n, x)
            rec("P1_posthoc", abs(r["effect"] - e) <= TOL and abs(r["cause"] - c) <= TOL and abs(r["system"] - c) <= TOL,
                f"n={n} x={x}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--rescore", action="store_true", help="re-score the stored results.json without recomputing")
    args = ap.parse_args()
    cs = cells(args.quick)
    if args.rescore:
        rows = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
    elif args.quick:
        rows = [run_cell(c) for c in cs]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    for r in rows:
        show(r)
    if args.quick:
        return
    by = {(r["kind"], r["place"], r["n"], r["x"]): r for r in rows}
    sc, miss = score(by)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m_ in miss.get(h, []):
            print(f"   miss {m_}")
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, followup_commit=FOLLOWUP_COMMIT,
            scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()}, misses=miss, rows=rows),
            indent=1) + "\n")


if __name__ == "__main__":
    main()
