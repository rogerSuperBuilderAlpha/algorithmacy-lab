"""Two-party hub alone and inside bigger hubs: PyPhi against the closed-form pair law (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/pair_in_context/run.py [--quick] [--write] [--jobs N]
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

from org_frontier.studies.pair_in_context import laws  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]


def sia_of(sub):
    sia = new_big_phi.sia(sub)
    part = getattr(sia, "partition", None)
    idx = list(sub.node_indices)
    cut = bits(np.asarray(part.cut_matrix(max(idx) + 1))[np.ix_(idx, idx)]) if part is not None and hasattr(part, "cut_matrix") else None
    return float(sia.phi), cut


def run_cell(cell):
    p, q = cell
    out = dict(p=p, q=q)
    out["standalone"] = sia_of(build(1, 1, p, q))
    sub3 = build(2, 2, p, q)
    out["triad"] = sia_of(sub3)[0]
    net3 = sub3.network
    out["ctx1_a"] = sia_of(pyphi.Subsystem(net3, (1, 1, 1), (0, 1)))
    out["ctx1_b"] = sia_of(pyphi.Subsystem(net3, (1, 1, 1), (0, 2)))
    out["people_pair"] = sia_of(pyphi.Subsystem(net3, (1, 1, 1), (1, 2)))[0]
    sub4 = build(3, 3, p, q)
    out["ctx2"] = sia_of(pyphi.Subsystem(sub4.network, (1, 1, 1, 1), (0, 1)))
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
        pr = PRED["cells"][f"{r['p']!r},{r['q']!r}"]
        lab = f"p={r['p']} q={r['q']}"
        rec("C1_people_pair_zero", abs(r["people_pair"]) <= BARS["zero_tol"], lab + f" phi={r['people_pair']}")
        rec("C2_triad", abs(r["triad"] - pr["triad"]) <= BARS["triad_tol"], lab + f" obs={r['triad']:.9f} pred={pr['triad']:.9f}")
        for h, key, ref in (("H1_standalone", "standalone", pr["standalone"]), ("H2_ctx1_a", "ctx1_a", pr["ctx1"]), ("H2_ctx1_b", "ctx1_b", pr["ctx1"]), ("H3_ctx2", "ctx2", pr["ctx2"])):
            phi, cut = r[key]
            rec(h + "_phi", abs(phi - ref["phi"]) <= BARS["phi_tol"], lab + f" obs={phi:.9f} pred={ref['phi']:.9f}")
            rec(h + "_cut", cut == ref["cut"], lab + f" obs={cut} pred={ref['cut']}")
        best = max(r["ctx1_a"][0], r["ctx1_b"][0], r["people_pair"])
        rec("H4_triad_vs_best_pair", (r["triad"] > best) == pr["triad_above_best_pair"], lab + f" triad={r['triad']:.6f} best_pair={best:.6f}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sc.items()}, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    cells = laws.cells()
    if a.quick:
        for c in ((0.1, 0.1), (0.2, laws.tie_q(0.2, 1))):
            r = run_cell(c)
            pr = PRED["cells"][f"{c[0]!r},{c[1]!r}"]
            print(f"p={c[0]} q={c[1]:.6f} standalone={r['standalone'][0]:.6f}/{r['standalone'][1]} pair_in_triad={r['ctx1_a'][0]:.6f}/{r['ctx1_a'][1]} triad={r['triad']:.6f} "
                  f"law_standalone={pr['standalone']['phi']:.6f} law_pair_in_triad={pr['ctx1']['phi']:.6f}")
        return
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cells))
    else:
        rows = [run_cell(c) for c in cells]
    sc, miss = score(rows)
    print(json.dumps(sc))
    if miss:
        print(json.dumps({h: v[:6] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1))


if __name__ == "__main__":
    main()
