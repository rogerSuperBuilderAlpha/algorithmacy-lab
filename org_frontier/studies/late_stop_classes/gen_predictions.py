"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.late_stop_classes.laws import cell_key, cell_rule, cells, control_cells, in_late_class, pyphi_order, tight_uniform  # noqa: E402

orders, out = {}, {}
for (m, k, p, q, x) in cells():
    orders.setdefault(m + 1, pyphi_order(m + 1))
    r = cell_rule(m, k, p, q, x, orders[m + 1])
    out[cell_key(m, k, p, q, x)] = dict(stop_index=r["stop_index"], tight=tight_uniform(m, k, x), late_class=in_late_class(m, k, x), n_cuts=len(orders[m + 1]))
ctl = {cell_key(*c): dict(tight=True) for c in control_cells()}
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out, control=ctl), separators=(",", ":")))
v = list(out.values())
never = [r for r in v if r["stop_index"] is None]
late = [r for r in v if r["stop_index"] is not None and r["stop_index"] > 8]
print(len(v), "cells; never stop", len(never), "(all tight:", all(r["tight"] for r in never), ", tight cells:", sum(1 for r in v if r["tight"]), ");",
      "late (>8):", len(late), "all in late class:", all(r["late_class"] for r in late), "; stop <= 8:", sum(1 for r in v if r["stop_index"] is not None and r["stop_index"] <= 8),
      "; late-class cells:", sum(1 for r in v if r["late_class"]), "; control cells:", len(ctl))
print(sorted(Counter(r["stop_index"] for r in late).items()))
