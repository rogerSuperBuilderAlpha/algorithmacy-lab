"""Write predictions.json from laws.py. No PyPhi."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.hub_cause_beyond_two import laws

HERE = Path(__file__).parent
cells = laws.cells()
n_on = sum(1 for c in cells if c[2] == "on")
n_off = sum(1 for c in cells if c[2] == "off")
n_known = sum(1 for m, k, state, *_ in cells if laws.known_cause_regime(k, m, state))
assert len(cells) == 224 and n_on == 112 and n_off == 112 and n_known == 64
assert len(cells) - n_known == 160
pred = {
    "n_networks": 224,
    "n_on": 112,
    "n_off": 112,
    "n_known_cause": 64,
    "n_other": 160,
    "bars": {
        "c1_linklaw": 1e-9,
        "c2_cause": 1e-9,
        "h1_miss": laws.MISS_BAR,
        "h2_double": 1e-9,
    },
    "expected": {
        "C1": "even-rate cause predictions match cause_effect_link_cuts at k=m",
        "C2": "64/64 known-regime cause at e=1 and e=2",
        "H1": "160/160 other networks miss the earlier cause formula by more than 0.001 at e=1 and e=2",
        "H2": "224/224 e=2 cause is 2x e=1 cause",
    },
}
(HERE / "predictions.json").write_text(json.dumps(pred, indent=1) + chr(10))
print("wrote", HERE / "predictions.json", "n", len(cells))
