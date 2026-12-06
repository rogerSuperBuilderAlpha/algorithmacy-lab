"""Post-hoc (after results.json; not pre-registered): where is the MAJ5 up-step at eta = 0.15, which the pre-registered window missed? (a first version restricted the search to eps <= 0.480 and found nothing; the up-step is in 0.480 to 0.485, outside the pre-registered window and the first version's range)

Run from the repo root: python org_frontier/studies/maj5_formula_test/posthoc.py --write   (about 25 minutes)
Scan whole Phi for MAJ5 at eta = 0.15 on eps = 0.400 ... 0.495 (step 0.005), take the neighbouring pair with the largest upward ratio
(over the whole 0.400 ... 0.495 grid; decay pairs are downward so cannot win), and bracket its crossing of the geometric mean by 8-point multi-section, 4 rounds.
Also records the divisor D = eta(1 - 2 eta) / (0.5 - eps*) and 1 - 2 eps* for the three MAJ5 steps known (eta = 0.15 here, 0.25 from maj5_boundary_scan, 0.30 from results.json).
"""
import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from org_frontier.studies.maj5_formula_test.run import W5, Q5  # noqa: E402
from org_frontier.studies.maj3_other_rules.run import whole  # noqa: E402

HERE = Path(__file__).parent
ETA = 0.15
GRID = [round(0.400 + 0.005 * i, 3) for i in range(20)]


def _w(eps):
    return whole(W5, Q5, ETA, eps)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    with Pool(8) as pool:
        vals = pool.map(_w, GRID)
        print("grid", dict(zip(GRID, vals)), flush=True)
        cand = [(vals[i + 1] / vals[i], i) for i in range(len(GRID) - 1)]
        ratio, i = max(cand)
        lo, hi, fa, fb = GRID[i], GRID[i + 1], vals[i], vals[i + 1]
        level = (fa * fb) ** 0.5
        print("largest up ratio", ratio, lo, hi, flush=True)
        log = []
        if ratio > 1.0:
            for _ in range(4):
                pts = [lo + (hi - lo) * (k + 1) / 9 for k in range(8)]
                vs = pool.map(_w, pts)
                log.append(list(zip(pts, vs)))
                nlo, nhi = lo, hi
                for p, v in zip(pts, vs):
                    if v < level:
                        nlo = p
                    else:
                        nhi = p
                        break
                lo, hi = nlo, nhi
                print("round", lo, hi, flush=True)
    res = json.loads((HERE / "results" / "results.json").read_text())
    s30 = res["state"]["0.3"]
    known = {"0.15": dict(bracket=[lo, hi], ratio=ratio), "0.25": dict(bracket=[0.46874942844078643, 0.4687501905197378]), "0.3": dict(bracket=[s30["lo"], s30["hi"]])}
    for k, v in known.items():
        eta = float(k)
        mid = sum(v["bracket"]) / 2
        v["divisor"] = eta * (1 - 2 * eta) / (0.5 - mid)
        v["one_minus_two_eps"] = 1 - 2 * mid
        print(k, v, flush=True)
    out = dict(grid=dict(zip(map(str, GRID), vals)), pair=[GRID[i], GRID[i + 1]], multisection=log, known=known)
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
