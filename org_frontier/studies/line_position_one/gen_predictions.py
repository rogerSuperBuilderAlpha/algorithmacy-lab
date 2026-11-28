"""Writes predictions.json from laws.py (no PyPhi call). Run from the repo root."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.line_position_one import laws  # noqa: E402

lc, hc, rc = laws.line_cells(), laws.hub_cells(), laws.random_cells()
digest = hashlib.sha256(json.dumps([[c["kind"], c["n"], c.get("i"), c.get("tpm"), list(c["state"])] for c in rc] + [[c["kind"], c["n"], c.get("q"), list(c["state"])] for c in lc + hc], separators=(",", ":")).encode()).hexdigest()
out = dict(
    seed=laws.SEED, n_cells=dict(line=len(lc), line_x0_equals_x1=sum(c["state"][0] == c["state"][1] for c in lc), hub_half=len(hc), indep=sum(c["kind"] == "indep" for c in rc), dep=sum(c["kind"] == "dep" for c in rc)),
    cells_sha256=digest,
    predictions=dict(
        H1="phi at position 1 is 0 (|phi| < 1e-9) in all line cells; the cut at position 1 severs exactly the links from nodes 1..n-1 into node 0",
        H2="the walk stops at position 0 or 1 in every line cell",
        H3="phi at position 0 is below -1e-9 exactly when PyPhi's specified cause state has c*_0 != x1 (otherwise above 1e-9)",
        H4="every line cell with x0 = x1 stops at position 1",
        H5="every node-0-independent random network has |phi| < 1e-9 at position 1 and stops at position 0 or 1",
        C1="in the dependent random networks (node 0 reads every node) |phi| > 1e-9 at position 1 in at least 99%; hub cells with p = 0.5 (hub ignores people) have |phi| < 1e-9 at position 1 in all",
        not_predicted="which of c*_0 = x0 or x1 PyPhi picks when x0 != x1 (an exact tie in likelihood); the share of those cells that stop at 0",
    ),
    bars=dict(C1_dependent_nonzero=0.99),
)
(Path(__file__).parent / "predictions.json").write_text(json.dumps(out, indent=1))
print(len(lc), len(hc), len(rc), digest[:12])
