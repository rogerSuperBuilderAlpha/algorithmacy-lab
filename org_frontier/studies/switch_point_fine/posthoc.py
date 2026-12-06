"""Post-hoc (after results.json; not pre-registered): is 1/switch a straight line in n, within the 0.001 resolution?

Each switch lies in (x - 0.001, x] (x = first grid point where the quiet state is not strongest; for OR4 the point below, 0.320, comes from swap_switch_point).
Run: python org_frontier/studies/switch_point_fine/posthoc.py --write
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    d = json.loads((HERE / "results" / "results.json").read_text())
    sw = {int(k): v for k, v in d["switch"].items()}
    lo = {n: sw[n] - 0.001 for n in sw}
    inv = {n: 1 / sw[n] for n in sw}
    inv_hi = {n: 1 / lo[n] for n in sw}  # 1/x is larger for the smaller x
    step = {f"{n}->{n + 1}": inv[n + 1] - inv[n] for n in (3, 4, 5)}
    feasible = []
    for i in range(0, 801):
        c = 0.20 + i * 0.0005
        # need b with inv[n] <= b + c n <= inv_hi[n] for all n
        b_lo = max(inv[n] - c * n for n in sw)
        b_hi = min(inv_hi[n] - c * n for n in sw)
        if b_lo <= b_hi:
            feasible.append(round(c, 4))
    out = dict(switch=sw, inverse_at_grid_point=inv, steps_of_inverse=step,
               line_in_inverse_feasible=bool(feasible), feasible_slope_range=[min(feasible), max(feasible)] if feasible else None)
    print(json.dumps(out, indent=1))
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
