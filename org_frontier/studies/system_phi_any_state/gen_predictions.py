"""Writes predictions.json from laws.py (no PyPhi phi call). Run from the repo root."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.system_phi_any_state.laws import TIE_SPEC, cell_key, cells, predict, pyphi_order  # noqa: E402

orders = {}
out = {}
for (m, k, p, q, x) in cells():
    n = m + 1
    orders.setdefault(n, pyphi_order(n))
    r = predict(m, k, p, q, x, order=orders[n])
    r["clean"] = bool(r["margin_c"] > TIE_SPEC and r["margin_e"] > TIE_SPEC)
    out[cell_key(m, k, p, q, x)] = r
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out), separators=(",", ":")))
c = list(out.values())
print(len(c), "cells;", sum(1 for r in c if r["clean"]), "clean;", sum(1 for r in c if r["short_circuit"]), "short-circuit;",
      sum(1 for r in c if not r["short_circuit"] and r["phi"] < -1e-9), "negative;", sum(1 for r in c if not r["short_circuit"] and abs(r["phi"]) <= 1e-9), "zero;",
      sum(1 for r in c if not r["short_circuit"] and r["phi"] > 1e-9), "positive;", sum(1 for r in c if r.get("stopped")), "stopped;",
      sum(1 for r in c if r.get("stopped") and abs(r["full_min_score"] - r["score"]) > 1e-9), "stopped-and-not-the-global-min")
