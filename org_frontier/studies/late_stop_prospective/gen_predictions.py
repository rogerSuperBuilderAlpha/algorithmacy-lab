"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.late_stop_prospective.laws import cell_key, cell_rule, cells, control_cells, in_late_class, pyphi_order, run_cells, tight_uniform  # noqa: E402

orders, out = {}, {}
for (m, k, p, q, x) in cells():
    if m + 1 not in orders:
        orders[m + 1] = pyphi_order(m + 1)
    tight = tight_uniform(m, k, x)
    r = dict(stop_index=None) if tight else cell_rule(m, k, p, q, x, orders[m + 1])  # tight cells never stop (derived in late_stop_classes); skip the full-list walk
    out[cell_key(m, k, p, q, x)] = dict(stop_index=r["stop_index"], tight=tight_uniform(m, k, x), late_class=in_late_class(m, k, x), n_cuts=len(orders[m + 1]), m=m)
ctl = {cell_key(*c): dict(tight=True) for c in control_cells()}
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out, control=ctl, not_run=[cell_key(*c) for c in cells() if c not in run_cells()]), separators=(",", ":")))
for m in (5, 6):
    v = [r for r in out.values() if r["m"] == m]
    late = [r for r in v if r["stop_index"] is not None and r["stop_index"] > 8]
    print(m, "cells", len(v), "never", sum(1 for r in v if r["stop_index"] is None), "tight", sum(r["tight"] for r in v), "late", len(late),
          "all late in class:", all(r["late_class"] for r in late), "class cells", sum(r["late_class"] for r in v), sorted(Counter(r["stop_index"] for r in late).items()))
print("run cells", len(run_cells()), "control", len(ctl), "not run", len(cells()) - len(run_cells()))
