"""A group of r people plus the hub, inside a bigger hub: PyPhi against the closed-form law (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/triad_in_context/run.py [--quick] [--write] [--jobs N]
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
from pyphi import new_big_phi  # noqa: E402

from org_frontier.studies.system_phi_closed_form import laws as closed  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import build  # noqa: E402
from org_frontier.studies.triad_in_context import laws  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
# (key, network people m, subsystem nodes, r, b)
SYSTEM_RUNS = (("2,1", 3, (0, 1, 2)), ("2,2", 4, (0, 1, 2)), ("3,1", 4, (0, 1, 2, 3)), ("1,3", 4, (0, 1)))


def family_of(part, idx):
    """hub->people if all r hub links out are cut and none in; people->hub if the reverse; else 'other'."""
    M = np.asarray(part.cut_matrix(max(idx) + 1))[np.ix_(idx, idx)]
    out_links, in_links = M[0, 1:], M[1:, 0]
    if out_links.all() and not in_links.any():
        return "hub->people"
    if in_links.all() and not out_links.any():
        return "people->hub"
    return "other"


def sia_row(sub):
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    fam = family_of(part, list(sub.node_indices)) if part is not None and hasattr(part, "cut_matrix") else None
    return dict(phi=float(sia.phi), family=fam, cause=float(sia.cause.phi) if getattr(sia, "cause", None) is not None else None,
                effect=float(sia.effect.phi) if getattr(sia, "effect", None) is not None else None)


def run_cell(cell):
    p, q = cell
    out = dict(p=p, q=q)
    nets = {m: build(m, m, p, q) for m in (2, 3, 4)}
    for m in (2, 3, 4):
        out[f"whole{m}"] = float(new_big_phi.sia(nets[m]).phi)
    n4 = nets[3].network
    out["people_only"] = float(new_big_phi.sia(pyphi.Subsystem(n4, (1, 1, 1, 1), (1, 2, 3))).phi)
    for key, m, idx in SYSTEM_RUNS:
        net = nets[m].network
        out["sys" + key] = sia_row(pyphi.Subsystem(net, (1,) * (m + 1), idx))
    return out


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        lab = f"p={r['p']} q={r['q']}"
        pr = PRED["cells"][f"{r['p']!r},{r['q']!r}"]
        rec("C1_people_only_zero", abs(r["people_only"]) <= BARS["zero_tol"], lab + f" phi={r['people_only']}")
        for m in (2, 3, 4):
            ref = closed.predict(m, r["p"], r["q"])["phi"]
            rec(f"C2_whole_m{m}", abs(r[f"whole{m}"] - ref) <= BARS["whole_tol"], lab + f" obs={r[f'whole{m}']:.9f} pred={ref:.9f}")
        for key, _, _ in SYSTEM_RUNS:
            o, e = r["sys" + key], pr[key]
            h = "H_" + key
            rec(h + "_phi", abs(o["phi"] - e["phi"]) <= BARS["phi_tol"], lab + f" obs={o['phi']:.9f} pred={e['phi']:.9f}")
            rec(h + "_family", o["family"] == e["family"], lab + f" obs={o['family']} pred={e['family']}")
            rec(h + "_cause", o["cause"] is not None and abs(o["cause"] - e["cause"]) <= BARS["phi_tol"], lab + f" obs={o['cause']} pred={e['cause']:.9f}")
            rec(h + "_effect", o["effect"] is not None and abs(o["effect"] - e["effect"]) <= BARS["phi_tol"], lab + f" obs={o['effect']} pred={e['effect']:.9f}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sc.items()}, miss


def power(rows):
    """H5: how many cells the stand-alone law (b = 0, same r) would miss, per system (computed from the rows)."""
    out = {}
    for key, _, _ in SYSTEM_RUNS:
        r_, _b = (int(x) for x in key.split(","))
        n = 0
        for r in rows:
            ref = laws.law(r_, 0, r["p"], r["q"])["phi"]
            n += abs(r["sys" + key]["phi"] - ref) > BARS["phi_tol"]
        out[key] = int(n)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    cells = laws.cells()
    if a.quick:
        for c in ((0.11, 0.12), (0.3, 0.03)):
            r = run_cell(c)
            pr = PRED["cells"][f"{c[0]!r},{c[1]!r}"]
            print(f"p={c[0]} q={c[1]} triad_in_four={r['sys2,1']['phi']:.6f}/{r['sys2,1']['family']} law={pr['2,1']['phi']:.6f}/{pr['2,1']['family']} "
                  f"triad_in_five={r['sys2,2']['phi']:.6f} law={pr['2,2']['phi']:.6f}")
        return
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cells))
    else:
        rows = [run_cell(c) for c in cells]
    sc, miss = score(rows)
    pw = power(rows)
    print(json.dumps(sc))
    print("power (cells the stand-alone law misses):", json.dumps(pw))
    if miss:
        print(json.dumps({h: v[:6] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, power=pw, misses=miss, rows=rows), indent=1))


if __name__ == "__main__":
    main()
