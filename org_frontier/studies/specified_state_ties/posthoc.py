"""POST-HOC (written after the run: H4 failed as written, 15/55). Splits H4's compound claim into its parts and looks at how float noise cuts the tied set.
Nothing in the pre-registered scores changes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.specified_state_ties.laws import cell_key  # noqa: E402

D = Path(__file__).parent
R = json.loads((D / "results" / "results.json").read_text())["rows"]
P = json.loads((D / "predictions.json").read_text())["cells"]
miss = gap_ok = pick_top = 0
group_sizes = []
widths = []
for r in R:
    pr = P[cell_key(r["m"], r["k"], r["p"], r["q"], tuple(int(c) for c in r["x"]))]
    if pr["n_tied_c"] <= 1:
        continue
    fl = r["c_float_tied"]
    top = max(fl.values())
    group_sizes.append(sum(1 for v in fl.values() if v == top))
    widths.append(top - min(fl.values()))
    if r["c_star"] != pr["c_star"]:
        miss += 1
        gap = r["c_float_pick"] - fl[pr["c_star"]]
        gap_ok += 0 < gap < 1e-12
        pick_top += r["c_float_pick"] == top
n_split = sum(1 for g, w in zip(group_sizes, widths) if w > 0)
out = dict(misses=miss, gap_positive_below_1e12=gap_ok, pick_is_float_max=pick_top, tie_instances=len(group_sizes),
           instances_split_by_float_noise=n_split, largest_float_spread=max(widths))
print(json.dumps(out))
(D / "results" / "posthoc.json").write_text(json.dumps(out))
