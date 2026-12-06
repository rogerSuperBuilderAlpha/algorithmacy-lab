"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.early_stop_rule.laws import cell_key, cell_rule, cells  # noqa: E402
from org_frontier.studies.system_phi_any_state.laws import pyphi_order  # noqa: E402

orders, out = {}, {}
for (m, k, p, q, x) in cells():
    orders.setdefault(m + 1, pyphi_order(m + 1))
    out[cell_key(m, k, p, q, x)] = dict(cell_rule(m, k, p, q, x, orders[m + 1]), n_cuts=len(orders[m + 1]))
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out), separators=(",", ":")))
v = list(out.values())
hist = Counter(r["stop_index"] for r in v)
print(len(v), "cells; never stop:", hist.get(None, 0), "; short circuit:", sum(1 for r in v if r["short_circuit"]), "; stop <= 8:", sum(1 for r in v if r["stop_index"] is not None and r["stop_index"] <= 8),
      "; stop at 1:", hist.get(1, 0), "; histogram", dict(sorted(hist.items(), key=lambda t: (t[0] is None, t[0] or 0))))
