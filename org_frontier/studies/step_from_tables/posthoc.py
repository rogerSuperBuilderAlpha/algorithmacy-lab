"""Post-hoc (after results.json; not pre-registered).

1. Retrodiction: the derivation's eps* against every bracket I had seen before deriving it (listed in hypotheses.md).
2. Case C1 (MAJ4, eta = 0.10, dual class, predicted 0.4945205): the pre-registered window ratio was 1.012, below the 1.02 threshold, so no bracket was made.
   Here the window is bisected anyway on the geometric mean of its ends (8 halvings, same as run.py) and the bracket is compared with the prediction.
Run from the repo root: python org_frontier/studies/step_from_tables/posthoc.py --write   (C1 reuses cached Phi values from run.py when present)
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.studies.step_from_tables.derivation import step_ones, step_zeros  # noqa: E402
from org_frontier.studies.step_from_tables import run as R  # noqa: E402

HERE = Path(__file__).parent
KNOWN = [  # (label, n, quota, eta, class, bracket low, bracket high) from earlier studies
    ("MAJ3 eta=0.25 (maj3 step)", 3, 2, 0.25, "ones", 0.4375, 0.4375),
    ("MAJ4 eta=0.25 first (maj4_boundary_scan)", 4, 3, 0.25, "ones", 0.4166663, 0.4166669),
    ("MAJ4 eta=0.25 second", 4, 3, 0.25, "zeros", 0.4807690, 0.4807697),
    ("MAJ4 eta=0.30 first", 4, 3, 0.30, "ones", 0.4217389, 0.4217395),
    ("MAJ4 eta=0.30 second", 4, 3, 0.30, "zeros", 0.4784857, 0.4784863),
    ("MAJ5 eta=0.15 (maj5_formula_test)", 5, 3, 0.15, "ones", 0.4818267, 0.4818275),
    ("MAJ5 eta=0.25 (maj5_boundary_scan)", 5, 3, 0.25, "ones", 0.4687494, 0.4687502),
    ("MAJ5 eta=0.30 (maj5_formula_test)", 5, 3, 0.30, "ones", 0.4662500, 0.4662512),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    rows = []
    for label, n, q, eta, cls, lo, hi in KNOWN:
        p = (step_ones if cls == "ones" else step_zeros)(n, q, eta)
        inside = lo - 1e-6 <= p <= hi + 1e-6
        rows.append(dict(label=label, derived=p, bracket=[lo, hi], inside=inside))
        print(f"{label}: derived {p:.7f} bracket ({lo:.7f}, {hi:.7f}] inside={inside}")
    out = dict(retrodiction=rows)
    c1 = R.run_case("C1")
    # force the bisection that run.py skipped
    n, q, eta, cls, thr = R.CASES["C1"]
    path = R.CACHE / "step_from_tables_C1.json"
    cache = json.loads(path.read_text()) if path.exists() else {}

    def val(eps):
        key = repr(round(eps, 12))
        if key not in cache:
            cache[key] = R.whole_mip(n, q, eta, eps)
            path.write_text(json.dumps(cache))
        return cache[key]

    ps = c1["predicted"]
    lo, hi = ps - R.HALF, ps + R.HALF
    a, b = val(lo)[0], val(hi)[0]
    level = (a * b) ** 0.5
    while hi - lo > R.TOL:
        m = (lo + hi) / 2
        if val(m)[0] > level:
            hi = m
        else:
            lo = m
    vlo, vhi = val(lo)[0], val(hi)[0]
    out["C1_forced_bisection"] = dict(predicted=ps, window_ratio=b / a, bracket=[lo, hi], bracket_values=[vlo, vhi], jump_factor=vhi / vlo,
                                      contains=lo - R.TOL <= ps <= hi + R.TOL)
    print("C1 forced bisection:", out["C1_forced_bisection"])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
