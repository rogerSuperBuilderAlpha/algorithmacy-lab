"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.full_search_cut.laws import cell_key, cells, predict  # noqa: E402
from org_frontier.studies.system_phi_any_state.laws import pyphi_order  # noqa: E402

orders, out = {}, {}
for (m, k, p, q, x) in cells():
    orders.setdefault(m + 1, pyphi_order(m + 1))
    out[cell_key(m, k, p, q, x)] = predict(m, k, p, q, x, orders[m + 1])
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out), separators=(",", ":")))
v = list(out.values())
print(len(v), "cells;", sum(1 for r in v if r["differs"]), "score differs;", sum(1 for r in v if r["phi_differs"]), "phi differs;",
      sum(1 for r in v if r["zero_trap"]), "zero-trap;", sum(1 for r in v if r["full_phi"] > 1e-9), "full-search positive;",
      sum(1 for r in v if r["full_phi"] < -1e-9), "full-search negative;", sum(1 for r in v if r["pyphi_phi"] > 1e-9), "pyphi positive;",
      sum(1 for r in v if r["stop_index"] is not None), "stopped")
