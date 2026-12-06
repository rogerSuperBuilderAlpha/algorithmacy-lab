"""Regenerate predictions.json from laws.py (no PyPhi call)."""
import json
from pathlib import Path
from org_frontier.studies.asymmetric_hub_cut import laws

HERE = Path(__file__).parent


def pack(row):
    value, m, state, p10, p01, q10, q01 = row
    return dict(value=value, m=m, state=state, p10=p10, p01=p01, q10=q10, q01=q01)


def extrema(fn):
    s1s, s2s = [], []
    for p10, p01, q10, q01 in laws.SETTINGS:
        for m in laws.MS:
            for state in ("on", "off"):
                s1s.append((fn(m, p10, p01, q10, q01, 1, state), m, state, p10, p01, q10, q01))
                if m >= 3:
                    s2s.append((fn(m, p10, p01, q10, q01, 2, state), m, state, p10, p01, q10, q01))
    s1s.sort()
    s2s.sort()
    return s1s, s2s


def main():
    es1, es2 = extrema(laws.predict_effect)
    ks1, ks2 = extrema(laws.predict_cause)
    pred = {
        "study": "asymmetric_hub_cut",
        "bars": {
            "c1_linklaw": 1e-6,
            "c2_system_phi": 1e-6,
            "h1_effect_one": 1e-6,
            "h2_cause_one": 1e-6,
            "h3_two": 1e-6,
            "h4_off_twin": 1e-6,
        },
        "settings": [list(s) for s in laws.SETTINGS],
        "m": list(laws.MS),
        "n_networks": len(laws.cells()),
        "smallest_e1_effect": pack(es1[0]),
        "largest_e1_effect": pack(es1[-1]),
        "smallest_e1_cause": pack(ks1[0]),
        "largest_e1_cause": pack(ks1[-1]),
        "smallest_e2_effect": pack(es2[0]),
        "largest_e2_effect": pack(es2[-1]),
        "smallest_e2_cause": pack(ks2[0]),
        "largest_e2_cause": pack(ks2[-1]),
    }
    (HERE / "predictions.json").write_text(json.dumps(pred, indent=2) + "\n")
    print(f"wrote {HERE / 'predictions.json'}: {pred['n_networks']} networks")


if __name__ == "__main__":
    main()
