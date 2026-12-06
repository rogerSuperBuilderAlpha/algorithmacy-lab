"""Triad versus dyad: PyPhi against the closed-form hub laws on a fresh (p, q) grid (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/triad_vs_dyad/run.py [--quick] [--write] [--jobs N]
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

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.studies.system_phi_closed_form.run import family as fam_counts  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402
from org_frontier.studies.triad_vs_dyad import laws  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
TOL = PRED["bars"]["phi_tol"]
ZTOL = PRED["bars"]["zero_tol"]


def sia_phi(sub):
    sia = new_big_phi.sia(sub)
    return float(sia.phi), sia


def reported_family(sia, m):
    part = getattr(sia, "partition", None)
    if part is None or not hasattr(part, "cut_matrix"):
        return None
    e, s, N = fam_counts(bits(part.cut_matrix(m + 1)), m)
    return "hub->people" if (e, s) == (m, 0) else ("people->hub" if (e, s) == (0, m) else "other")


def run_cell(cell):
    p, q = cell
    out = dict(p=p, q=q)
    out["dyad"], _ = sia_phi(build(1, 1, p, q))
    sub3 = build(2, 2, p, q)
    out["triad"], s3 = sia_phi(sub3)
    out["triad_family"] = reported_family(s3, 2)
    net3 = sub3.network
    st3 = (1, 1, 1)
    out["dyad_ctx_1"], _ = sia_phi(pyphi.Subsystem(net3, st3, (0, 1)))
    out["dyad_ctx_2"], _ = sia_phi(pyphi.Subsystem(net3, st3, (0, 2)))
    out["people_pair"], _ = sia_phi(pyphi.Subsystem(net3, st3, (1, 2)))
    sub4 = build(3, 3, p, q)
    out["tetrad"], s4 = sia_phi(sub4)
    out["tetrad_family"] = reported_family(s4, 3)
    out["triad_ctx"], _ = sia_phi(pyphi.Subsystem(sub4.network, (1, 1, 1, 1), (0, 1, 2)))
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
        pr = PRED["cells"][f"{r['p']},{r['q']}"]
        lab = f"p={r['p']} q={r['q']}"
        rec("C1", abs(r["dyad"] - pr["dyad"]) <= TOL, lab + f" obs={r['dyad']:.9f} pred={pr['dyad']:.9f}")
        rec("C2_triad", abs(r["triad"] - pr["triad"]) <= TOL, lab + f" obs={r['triad']:.9f} pred={pr['triad']:.9f}")
        rec("C2_tetrad", abs(r["tetrad"] - pr["tetrad"]) <= TOL, lab + f" obs={r['tetrad']:.9f} pred={pr['tetrad']:.9f}")
        rec("H1_dyad_ctx", abs(r["dyad_ctx_1"] - r["dyad"]) <= ZTOL and abs(r["dyad_ctx_2"] - r["dyad"]) <= ZTOL, lab + f" ctx={r['dyad_ctx_1']},{r['dyad_ctx_2']} dyad={r['dyad']}")
        rec("H1_people_pair_zero", abs(r["people_pair"]) <= ZTOL, lab + f" phi={r['people_pair']}")
        rec("H1_triad_ctx", abs(r["triad_ctx"] - r["triad"]) <= ZTOL, lab + f" ctx={r['triad_ctx']} triad={r['triad']}")
        best_pair = max(r["dyad_ctx_1"], r["dyad_ctx_2"], r["people_pair"])
        rec("H2", (r["triad"] > best_pair) == pr["triad_above_dyad"], lab + f" triad={r['triad']:.6f} best_pair={best_pair:.6f}")
        rec("H3", (r["tetrad"] > r["triad_ctx"]) == pr["tetrad_above_triad"], lab + f" tetrad={r['tetrad']:.6f} triad_ctx={r['triad_ctx']:.6f}")
        rec("H4_triad", r["triad_family"] == pr["triad_family"], lab + f" obs={r['triad_family']} pred={pr['triad_family']}")
        rec("H4_tetrad", r["tetrad_family"] == pr["tetrad_family"], lab + f" obs={r['tetrad_family']} pred={pr['tetrad_family']}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sc.items()}, miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    cells = laws.cells()
    if a.quick:
        for c in ((0.02, 0.02), (0.08, 0.1)):
            r = run_cell(c)
            pr = PRED["cells"][f"{c[0]},{c[1]}"]
            print(f"p={c[0]} q={c[1]} standalone_dyad={r['dyad']:.6f} closed_form={pr['dyad']:.6f} match={abs(r['dyad'] - pr['dyad']) <= TOL} in_context_dyad={r['dyad_ctx_1']:.6f}")
        return
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cells))
    else:
        rows = [run_cell(c) for c in cells]
    sc, miss = score(rows)
    print(json.dumps(sc, indent=1))
    if miss:
        print(json.dumps({h: v[:6] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1))


if __name__ == "__main__":
    main()
