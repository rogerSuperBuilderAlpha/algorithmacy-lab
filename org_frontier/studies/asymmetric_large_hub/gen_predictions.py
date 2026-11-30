"""Write predictions.json from laws.py. No PyPhi."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.asymmetric_large_hub import laws

HERE = Path(__file__).parent
cells = laws.cells()
assert len(cells) == 16
n_even = sum(1 for p10, p01, q10, q01 in laws.SETTINGS if laws.is_symmetric(p10, p01, q10, q01))
# two even 4-tuples, one m, but C1 is formula-vs-formula (no state doubling needed)
pred = {
    "n_networks": 16,
    "m": 6,
    "n_even_tuples": n_even,
    "bars": {
        "c1_linklaw": 1e-9,
        "c2_system_phi": 1e-9,
        "h1_people": 1e-9,
        "h2_hub": 1e-9,
        "h2_double": 1e-9,
        "h3_mixed": 1e-9,
        "h4_people_cells": 0.0,
    },
    "expected": {
        "C1": "even-rate predictions match the even-rate laws at m=6",
        "C2": "16/16 system phi",
        "H1": "16/16 people s=1 and 16/16 people s=2, both sides",
        "H2": "16/16 hub e=1 and 16/16 hub e=2, both sides; e=2 is 2x e=1",
        "H3": "16/16 mixed (1,1), both sides",
        "H4": "exact 0.0 people-to-people cells, people and mixed, both sides, 16 networks",
    },
}
(HERE / "predictions.json").write_text(json.dumps(pred, indent=1) + chr(10))
print("wrote", HERE / "predictions.json")
