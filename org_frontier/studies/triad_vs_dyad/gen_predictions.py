"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.triad_vs_dyad import laws  # noqa: E402

cells = laws.predictions()
out = dict(
    grid=dict(p=list(laws.PS), q=list(laws.QS), n_cells=len(cells)), cells=cells,
    counts=dict(triad_above_dyad=sum(c["triad_above_dyad"] for c in cells.values()), triad_below_dyad=[k for k, c in cells.items() if not c["triad_above_dyad"]],
                tetrad_above_triad=sum(c["tetrad_above_triad"] for c in cells.values()), tetrad_above_triad_cells=[k for k, c in cells.items() if c["tetrad_above_triad"]],
                min_abs_margin_triad_dyad=min(abs(c["triad"] - c["dyad"]) for c in cells.values()), min_abs_margin_tetrad_triad=min(abs(c["tetrad"] - c["triad"]) for c in cells.values())),
    bars=dict(phi_tol=1e-6, zero_tol=1e-9),
)
(Path(__file__).parent / "predictions.json").write_text(json.dumps(out, indent=1))
print(out["counts"]["triad_above_dyad"], out["counts"]["triad_below_dyad"], out["counts"]["tetrad_above_triad"])
