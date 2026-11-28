"""Does MAJ5 have a whole-Phi step in the flip noise eps at eta = 0.25? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/maj5_boundary_scan/run.py --quick   # CI: MAJ3 control values, seconds
  python org_frontier/studies/maj5_boundary_scan/run.py --write   # full run (about 30 minutes: MAJ5 costs about 130 s per point)
"""
import argparse
import json
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import is_step, whole  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "65077e5dce3283e1e53b0682610bab24aae16645"
W5, Q5 = (1, 1, 1, 1, 1), 3
ETA = 0.25
GRID = [round(0.400 + 0.005 * i, 3) for i in range(20)]
MAJ3_STAR = 0.4375
TOL = 1e-6
SECTIONS = 8


def _w(eps):
    return whole(W5, Q5, ETA, eps)


def multisection(pool, lo, hi, flo, fhi):
    """Bracket the crossing of the geometric mean of flo, fhi, 8 interior points per round, until the width is below 1e-6."""
    mid = (flo * fhi) ** 0.5
    lo_high = flo > mid
    log = []
    while hi - lo > TOL:
        pts = [lo + (hi - lo) * (i + 1) / (SECTIONS + 1) for i in range(SECTIONS)]
        vs = pool.map(_w, pts)
        log.append(dict(points=pts, values=vs))
        new_lo, new_hi = lo, hi
        for p, v in zip(pts, vs):
            if (v > mid) == lo_high:
                new_lo = p
            else:
                new_hi = p
                break
        lo, hi = new_lo, new_hi
        print("round", lo, hi, flush=True)
    return lo, hi, mid, log


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for eps in (0.43, 0.445):
            print(f"MAJ3 eta=0.25 eps={eps} whole={whole((1, 1, 1), 2, ETA, eps):.6f}")
        return
    c1, c2 = whole((1, 1, 1), 2, ETA, 0.43), whole((1, 1, 1), 2, ETA, 0.445)
    print(f"control MAJ3 eta=0.25: eps=0.43 {c1:.6f} (stored 0.025077); eps=0.445 {c2:.6f} (stored 0.062869)")
    if abs(c1 - 0.025077) > 1e-6 or abs(c2 - 0.062869) > 1e-6:
        raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
    with Pool(8) as pool:
        vals = pool.map(_w, GRID)
        print("grid", dict(zip(GRID, vals)), flush=True)
        scored = [i for i in range(len(GRID) - 1) if GRID[i + 1] <= 0.480 + 1e-9 and is_step(vals[i], vals[i + 1])]
        steps = [(GRID[i], GRID[i + 1], vals[i], vals[i + 1]) for i in scored]
        res = dict(pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, control=dict(eps0_43=c1, eps0_445=c2),
                   grid=dict(zip(map(str, GRID), vals)), steps=steps)
        bracket = None
        if steps:
            a, b, fa, fb = steps[0]
            lo, hi, level, log = multisection(pool, a, b, fa, fb)
            bracket = [lo, hi]
            res.update(bracket=bracket, level=level, multisection_log=log)
    S = {}
    S["H1"] = (len(steps) >= 1, f"{len(steps)} steps in 0.400 … 0.480: {[(s[0], s[1]) for s in steps]}")
    S["H2"] = (len(steps) == 1, f"{len(steps)} steps")
    if steps:
        S["H3"] = (steps[0][3] > steps[0][2], f"first step {steps[0][0]} → {steps[0][1]}: {steps[0][2]:.6f} → {steps[0][3]:.6f}")
        mid = sum(bracket) / 2
        S["H4"] = (abs(mid - MAJ3_STAR) > 0.001, f"bracket ({bracket[0]:.7f}, {bracket[1]:.7f}), distance from 0.4375 = {abs(mid - MAJ3_STAR):.5f}")
        S["H5"] = (bracket[0] > MAJ3_STAR and bracket[1] <= 0.480, f"bracket ({bracket[0]:.7f}, {bracket[1]:.7f}) against (0.4375, 0.480]")
    S["H6"] = (vals[-1] < vals[0], f"whole Φ {vals[0]:.6f} at ε = 0.400, {vals[-1]:.6f} at ε = 0.495")
    low = [(e, v) for e, v in zip(GRID, vals) if v <= 1e-6]
    S["H7"] = (not low, f"{len(low)} of 20 points at or below 1e-6" + ("" if not low else f", first {low[:3]}"))
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    for h in ("H3", "H4", "H5"):
        if h not in S:
            res["scores"][h] = ("NOT TESTED", "no step in 0.400 … 0.480")
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED", "NOT TESTED")}
    for k, v in sorted(res["scores"].items()):
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
