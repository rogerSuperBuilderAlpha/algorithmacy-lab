"""PyPhi against the family-tie predictions in laws.py (hypotheses.md, predictions.json: committed before this ran).

Run from the repo root: python org_frontier/studies/family_ties_r_ge2/run.py [--quick] [--write] [--jobs N]
Partial results go to results/partial.jsonl so a long run can be resumed with --resume.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.studies.family_ties_r_ge2 import laws  # noqa: E402
from org_frontier.studies.system_phi_from_links.run import bits, build  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
HERE = Path(__file__).parent
PRED = json.loads((HERE / "predictions.json").read_text())
BARS = PRED["bars"]
PRED_BY = {(c["kind"], c["r"], c["b"], c["p"], c["tag"]): c for c in PRED["cells"]}


def sia_of(net, state, idx):
    sia = new_big_phi.sia(pyphi.Subsystem(net, state, idx))
    part = getattr(sia, "partition", None)
    cut = None
    if part is not None and hasattr(part, "cut_matrix"):
        cm = np.asarray(part.cut_matrix(max(idx) + 1))
        cut = bits(cm[np.ix_(idx, idx)])
    return float(sia.phi), cut


def run_cell(cell):
    """cell is a laws.cells() record (kind, r, b, p, q, tag)."""
    r, b, p, q = cell["r"], cell["b"], cell["p"], cell["q"]
    m = r + b
    net = build(m, m, p, q).network
    state = (1,) * (m + 1)
    idx = tuple(range(r + 1))
    phi, cut = sia_of(net, state, idx)
    return dict(kind=cell["kind"], r=r, b=b, p=p, q=q, tag=cell["tag"], phi=phi, cut=cut)


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        sc[h][0] += int(bool(ok))
        if not ok:
            miss.setdefault(h, []).append(lab)

    for row in rows:
        key = (row["kind"], row["r"], row["b"], row["p"], row["tag"])
        pred = PRED_BY[key]
        lab = f"{row['kind']} r={row['r']} b={row['b']} p={row['p']} tag={row['tag']} obs_phi={row['phi']:.9f} obs_cut={row['cut']}"
        if row["kind"] == "pair":
            rec("C1_pair_doubles_phi", abs(row["phi"] - pred["phi"]) <= BARS["phi_tol"], lab + f" pred={pred['phi']:.9f}")
            rec("C1_pair_doubles_cut", row["cut"] == pred["cut"], lab + f" pred_cut={pred['cut']}")
            continue
        if row["tag"] in ("tie-delta", "tie+delta"):
            rec("C2_off_tie_phi", abs(row["phi"] - pred["phi"]) <= BARS["phi_tol"], lab + f" pred={pred['phi']:.9f}")
            rec("C2_off_tie_cut", row["cut"] == pred["cut"], lab + f" pred_cut={pred['cut']}")
            rec("C2_off_tie_not_both", row["cut"] != pred["both_cut"], lab + f" both={pred['both_cut']}")
            want_cut = pred["people_cut"] if row["tag"] == "tie-delta" else pred["hub_cut"]
            rec("C3_sides_opposite", row["cut"] == want_cut, lab + f" want={want_cut}")
            continue
        # tie
        rec("H1_no_doubling_matches_law", abs(row["phi"] - pred["phi"]) <= BARS["phi_tol"], lab + f" pred={pred['phi']:.9f}")
        rec("H1_not_the_double", abs(row["phi"] - pred["doubled_phi"]) > BARS["double_margin"], lab + f" doubled={pred['doubled_phi']:.9f}")
        single = row["cut"] in (pred["hub_cut"], pred["people_cut"])
        rec("H2_cut_is_one_family", single, lab + f" hub={pred['hub_cut']} people={pred['people_cut']}")
        rec("H2_cut_is_not_both", row["cut"] != pred["both_cut"], lab + f" both={pred['both_cut']}")
    return {h: dict(ok=v[0], of=v[1]) for h, v in sorted(sc.items())}, miss


def quick():
    # Two short, distinctive cells: a known pair double, and a stand-alone triad at its p=0.14 tie and a step past it.
    cells = [
        next(c for c in laws.cells() if c["kind"] == "pair" and c["b"] == 0 and c["p"] == 0.14),
        next(c for c in laws.cells() if c["kind"] == "group" and c["r"] == 2 and c["b"] == 0 and c["p"] == 0.14 and c["tag"] == "tie"),
        next(c for c in laws.cells() if c["kind"] == "group" and c["r"] == 2 and c["b"] == 0 and c["p"] == 0.14 and c["tag"] == "tie+delta"),
    ]
    out = []
    for c in cells:
        row = run_cell(c)
        pred = PRED_BY[(c["kind"], c["r"], c["b"], c["p"], c["tag"])]
        out.append((c, row, pred))
    pair, tie, step = out
    def fmt(row, pred):
        return f"phi={row['phi']:.6f}/{row['cut']} law={pred['phi']:.6f}"
    print(
        f"pair p=0.14 q=0.14 {fmt(pair[1], pair[2])} "
        f"triad_tie p=0.14 {fmt(tie[1], tie[2])} "
        f"triad_step {fmt(step[1], step[2])}"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        quick()
        return
    HERE.joinpath("results").mkdir(exist_ok=True)
    partial = HERE / "results" / "partial.jsonl"
    rows = []
    if a.resume and partial.exists():
        rows = [json.loads(x) for x in partial.read_text().splitlines() if x.strip()]
    done = {(r["kind"], r["r"], r["b"], r["p"], r["tag"]) for r in rows}
    todo = [c for c in laws.cells() if (c["kind"], c["r"], c["b"], c["p"], c["tag"]) not in done]
    with ProcessPoolExecutor(max(1, a.jobs)) as ex:
        for r in ex.map(run_cell, todo):
            rows.append(r)
            with open(partial, "a") as f:
                f.write(json.dumps(r) + "\n")
            print(f"{r['kind']} r={r['r']} b={r['b']} p={r['p']} tag={r['tag']} phi={r['phi']:.6f} cut={r['cut']}", flush=True)
    rows.sort(key=lambda r: (r["kind"], r["r"], r["b"], r["p"], r["tag"]))
    sc, miss = score(rows)
    print(json.dumps(sc))
    if miss:
        print(json.dumps({h: v[:8] for h, v in miss.items()}, indent=1))
    if a.write:
        (HERE / "results" / "results.json").write_text(
            json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, rows=rows), indent=1)
        )
        partial.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
