"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.position_one_proof.laws import cell_key, cells, control_cells, predict  # noqa: E402

out = {cell_key(*c): predict(*c) for c in cells()}
ctl = {cell_key(*c): predict(*c) for c in control_cells()}
(Path(__file__).parent / "predictions.json").write_text(json.dumps(dict(cells=out, control=ctl), separators=(",", ":")))
v = list(out.values())
print(len(v), "cells;", sum(1 for r in v if r["positive"]), "positive at position 1; min phi1", min(r["phi1"] for r in v), "; control", len(ctl), "cells, max |phi1| predicted", max(abs(r["phi1"]) for r in ctl.values()))
