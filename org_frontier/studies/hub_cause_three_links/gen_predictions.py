"""Write predictions.json from laws.py. No PyPhi."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.hub_cause_three_links import laws

HERE = Path(__file__).parent
cells = laws.cells()
n_on = sum(1 for c in cells if c[2] == "on")
n_off = sum(1 for c in cells if c[2] == "off")
n_known = sum(1 for m, k, state, *_ in cells if laws.known_cause_regime(k, m, state))
assert len(cells) == 192 and n_on == 96 and n_off == 96 and n_known == 48
for m, k, state, p10, p01, q10, q01 in cells:
    dnew = laws.D(m, k, p10, p01, q10, q01, state)
    dold = laws.old_D(m, k, p10, p01, q10, q01, state)
    if laws.known_cause_regime(k, m, state):
        assert abs(dnew - dold) <= 1e-12, (m, k, state, dnew, dold)
    else:
        assert abs(dnew - dold) > 1e-6, (m, k, state, dnew, dold)
    # effect should scale: e=3 is 3x e=1
    e1 = laws.predict_effect(m, p10, p01, q10, q01, 1, state)
    e3 = laws.predict_effect(m, p10, p01, q10, q01, 3, state)
    assert abs(e3 - 3 * e1) <= 1e-12
pred = {
    "n_networks": 192,
    "n_on": 96,
    "n_off": 96,
    "n_known_cause": 48,
    "n_other": 144,
    "bars": {
        "c1_D": 1e-9,
        "c2_effect": 1e-9,
        "c3_cause": 1e-9,
        "h1_e1": 1e-9,
        "h2_e3": 1e-9,
        "h3_triple": 1e-9,
    },
    "expected": {
        "C1": "in the two known regimes, D equals the earlier D",
        "C2": "192/192 measured forward-looking cost matches the quota-independent formula at e=1 and e=3",
        "C3": "48/48 known-regime cause matches the earlier formula at e=1 and e=3",
        "H1": "192/192 one-link cause equals effect / D",
        "H2": "192/192 three-link cause equals effect / D",
        "H3": "192/192 e=3 cause is 3x e=1 cause",
    },
}
(HERE / "predictions.json").write_text(json.dumps(pred, indent=1) + chr(10))
print("wrote", HERE / "predictions.json", "n", len(cells))
