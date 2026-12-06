"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.specified_state_ties.laws import cell_key, cells, predict  # noqa: E402
from org_frontier.studies.system_phi_any_state.laws import pyphi_order  # noqa: E402

orders, out = {}, {}
for (m, k, p, q, x) in cells():
    orders.setdefault(m + 1, pyphi_order(m + 1))
    out[cell_key(m, k, p, q, x)] = predict(m, k, p, q, x, orders[m + 1])
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out), separators=(",", ":")))
v = list(out.values())
tc = sum(1 for r in v if r["n_tied_c"] > 1)
te = sum(1 for r in v if r["n_tied_e"] > 1)
anyt = sum(1 for r in v if r["n_tied_c"] > 1 or r["n_tied_e"] > 1)
inst = sum((r["n_tied_c"] > 1) + (r["n_tied_e"] > 1) for r in v)
print(len(v), "cells;", anyt, "with a tie;", tc, "cause ties;", te, "effect ties;", inst, "tie instances;",
      sum(1 for r in v if not r["short_circuit"] and r["phi"] < -1e-9), "negative;", sum(1 for r in v if not r["short_circuit"] and abs(r["phi"]) <= 1e-9), "zero;",
      sum(1 for r in v if not r["short_circuit"] and r["phi"] > 1e-9), "positive")
