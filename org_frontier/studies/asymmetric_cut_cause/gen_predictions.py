"""Regenerate predictions.json from laws.py (no PyPhi call)."""
import json
from pathlib import Path
from org_frontier.studies.asymmetric_cut_cause import laws

HERE = Path(__file__).parent


def pack(row):
    value, m, state, p10, p01, q10, q01 = row
    return dict(value=value, m=m, state=state, p10=p10, p01=p01, q10=q10, q01=q01)


def main():
    s1s, s2s = [], []
    for p10, p01, q10, q01 in laws.SETTINGS:
        for m in laws.MS:
            for state in ("on", "off"):
                s1s.append((laws.predict(m, p10, p01, q10, q01, 1, state), m, state, p10, p01, q10, q01))
                if m >= 3:
                    s2s.append((laws.predict(m, p10, p01, q10, q01, 2, state), m, state, p10, p01, q10, q01))
    s1s.sort()
    s2s.sort()
    pred = {
        "study": "asymmetric_cut_cause",
        "bars": {
            "c1_linklaw": 1e-6,
            "c2_system_phi": 1e-6,
            "c3_effect_over_D": 1e-6,
            "h1_one_person": 1e-6,
            "h2_two_person": 1e-6,
            "h3_people_cells": 1e-6,
            "h4_off_twin": 1e-6,
        },
        "settings": [list(s) for s in laws.SETTINGS],
        "m": list(laws.MS),
        "n_networks": len(laws.cells()),
        "smallest_s1": pack(s1s[0]),
        "largest_s1": pack(s1s[-1]),
        "smallest_s2": pack(s2s[0]),
        "largest_s2": pack(s2s[-1]),
    }
    (HERE / "predictions.json").write_text(json.dumps(pred, indent=2) + "\n")
    print(f"wrote {HERE / 'predictions.json'}: {pred['n_networks']} networks")


if __name__ == "__main__":
    main()
