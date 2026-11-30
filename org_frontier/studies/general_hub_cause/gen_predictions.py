"""Write predictions.json from laws.py. No PyPhi."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.general_hub_cause import laws

HERE = Path(__file__).parent
cells = laws.cells()
n_on = sum(1 for c in cells if c[2] == "on")
n_off = sum(1 for c in cells if c[2] == "off")
n_known = sum(1 for m, k, state, *_ in cells if laws.known_cause_regime(k, m, state))
assert len(cells) == 224 and n_on == 112 and n_off == 112 and n_known == 64
# formula-to-formula: new D equals old D in the known regimes, and not outside
for m, k, state, p10, p01, q10, q01 in cells:
    dnew = laws.D(m, k, p10, p01, q10, q01, state)
    dold = laws.old_D(m, k, p10, p01, q10, q01, state)
    if laws.known_cause_regime(k, m, state):
        assert abs(dnew - dold) <= 1e-12, (m, k, state, dnew, dold)
    else:
        assert abs(dnew - dold) > 1e-6, (m, k, state, dnew, dold)
pred = {
    "n_networks": 224,
    "n_on": 112,
    "n_off": 112,
    "n_known_cause": 64,
    "n_other": 160,
    "bars": {
        "c1_D": 1e-9,
        "c2_cause": 1e-9,
        "c3_effect": 1e-9,
        "h1_e1": 1e-9,
        "h2_e2": 1e-9,
        "h3_double": 1e-9,
    },
    "expected": {
        "C1": "in the two known regimes, the new D equals the earlier D",
        "C2": "64/64 known-regime cause matches the earlier formula at e=1 and e=2",
        "C3": "224/224 measured forward-looking cost matches the quota-independent formula at e=1 and e=2",
        "H1": "224/224 one-link cause equals effect / new D",
        "H2": "224/224 two-link cause equals effect / new D",
        "H3": "224/224 e=2 cause is 2x e=1 cause",
    },
}
(HERE / "predictions.json").write_text(json.dumps(pred, indent=1) + chr(10))
print("wrote", HERE / "predictions.json", "n", len(cells))
