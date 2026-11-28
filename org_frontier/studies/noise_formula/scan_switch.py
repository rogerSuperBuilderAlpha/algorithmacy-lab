"""Post-hoc scan (not pre-registered): where does the coordinator-side minimum partition stop being the
complete cut? Mediator placement, "any yes", n = 2..5, r from 0.20 to 0.46 in steps of 0.01.

Run from the repo root: python org_frontier/studies/noise_formula/scan_switch.py [--write]
"""
import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.studies.noise_formula.run import F, run_cell  # noqa: E402

NS = (2, 3, 4, 5)
RS = [round(0.20 + 0.01 * i, 2) for i in range(27)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    cs = [("any", n, "mediator", r) for n in NS for r in RS]
    with ProcessPoolExecutor(args.jobs) as ex:
        rows = list(ex.map(run_cell, cs))
    summary = {}
    for n in NS:
        rs = [x for x in rows if x["n"] == n]
        first = next((x["r"] for x in rs if x["parts"] == 2), None)
        last_complete = max(x["r"] for x in rs if x["parts"] == n + 1)
        a_first = (1 - first) ** n if first is not None else None
        a_last = (1 - last_complete) ** n
        summary[n] = dict(last_complete_cut=last_complete, first_two_part=first,
                          a_at_last_complete=a_last, a_at_first_two_part=a_first)
        print(f"n={n} last complete-cut r={last_complete} (a={a_last:.6f}); "
              f"first two-part r={first} (a={a_first:.6f})")
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        slim = [dict(n=x["n"], r=x["r"], parts=x["parts"], cause=x["cause"]["phi"], effect=x["effect"]["phi"],
                     F=F(x["n"], x["r"])) for x in rows]
        (out / "scan_switch.json").write_text(json.dumps(dict(summary=summary, rows=slim), indent=1) + "\n")


if __name__ == "__main__":
    main()
