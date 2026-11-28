"""Post-hoc (after results.json; not pre-registered): is the MAJ3 'jump' a jump in eta or in eps, and where exactly is it?

Bisection on whether whole Phi is on the high branch. Run: python -m org_frontier.studies.maj3_jump_location.posthoc --write
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.maj3_jump_location.run import whole

HERE = Path(__file__).parent


def f(eps, eta):
    return whole((eps, eta))["whole_phi"]


def bisect_eta(eps, lo, hi, tol):
    mid_val = (f(eps, lo) * f(eps, hi)) ** 0.5
    while hi - lo > tol:
        m = (lo + hi) / 2
        if f(eps, m) < mid_val:
            lo = m
        else:
            hi = m
    return lo, hi


def bisect_eps(eta, lo, hi, tol):
    mid_val = (f(lo, eta) * f(hi, eta)) ** 0.5
    while hi - lo > tol:
        m = (lo + hi) / 2
        if f(m, eta) < mid_val:
            lo = m
        else:
            hi = m
    return lo, hi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    out = {}
    out["eta_jump_at_eps_0.44"] = bisect_eta(0.44, 0.199, 0.200, 1e-7)
    out["table"] = {f"eps={e} eta={h}": f(e, h) for e in (0.40, 0.42, 0.43, 0.435, 0.44, 0.445, 0.45, 0.46, 0.48, 0.50) for h in (0.19, 0.20, 0.21)}
    out["eps_jump_at_eta_0.19"] = bisect_eps(0.19, 0.44, 0.445, 1e-7)
    out["eps_jump_at_eta_0.21"] = bisect_eps(0.21, 0.435, 0.445, 1e-7)
    out["fit_eps_star_eq_0.5_minus_0.5eta_plus_eta_squared"] = {str(h): 0.5 - 0.5 * h + h * h for h in (0.19, 0.20, 0.21)}
    print(json.dumps({k: v for k, v in out.items() if k != "table"}, indent=1))
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
