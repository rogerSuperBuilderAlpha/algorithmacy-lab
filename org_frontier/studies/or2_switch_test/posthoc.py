"""Post-hoc (after results.json showed no switch on the pre-registered grid; not pre-registered).

Where is the n = 2 switch, and how do 1/x steps look with it? Bisection on 'quiet state is a strongest state'.
Run: python org_frontier/studies/or2_switch_test/posthoc.py --write
"""
import argparse
import json
from pathlib import Path

from org_frontier.studies.or2_switch_test.run import point

HERE = Path(__file__).parent


def bisect(n, lo, hi, tol):
    assert point(n, lo)["quiet_is_strongest"] and not point(n, hi)["quiet_is_strongest"]
    while hi - lo > tol:
        m = (lo + hi) / 2
        if point(n, m)["quiet_is_strongest"]:
            lo = m
        else:
            hi = m
    return lo, hi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    scan = {}
    for x in [0.408, 0.409, 0.4095, 0.41] + [round(0.43 + 0.02 * i, 2) for i in range(9)]:
        r = point(2, x)
        scan[str(x)] = dict(quiet=r["quiet_phi"], target=r["target_phi"], strongest=r["strongest"], quiet_is_strongest=r["quiet_is_strongest"])
        print(f"OR2 x={x} quiet={r['quiet_phi']:.6f} target={r['target_phi']:.6f} strongest={r['strongest']}")
    lo2, hi2 = bisect(2, 0.409, 0.4095, 1e-7)
    lo3, hi3 = bisect(3, 0.357, 0.358, 1e-6)
    inv2, inv3 = 1 / hi2, 1 / hi3
    out = dict(scan=scan, or2_switch_between=[lo2, hi2], or3_switch_between=[lo3, hi3], inv_or2=inv2, inv_or3=inv3,
               step_inv_2_to_3=inv3 - inv2, steps_inv_3_to_6_from_grid=[1 / 0.321 - 1 / 0.358, 1 / 0.292 - 1 / 0.321, 1 / 0.268 - 1 / 0.292],
               line_prediction_n2=[0.4022, 0.4024])
    print(json.dumps({k: v for k, v in out.items() if k != "scan"}, indent=1))
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
