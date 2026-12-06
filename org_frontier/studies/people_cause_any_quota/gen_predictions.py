"""Write predictions.json for people_cause_any_quota. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.people_cause_any_quota import laws

HERE = Path(__file__).parent


def main():
    ok = 0
    of = 0
    for p10, p01, q10, q01 in laws.SETTINGS:
        for m in laws.MS:
            of += 1
            new = laws.predict(m, m, p10, p01, q10, q01, laws.S)
            old = laws.predict_known(m, p10, p01, q10, q01, laws.S)
            if abs(new - old) <= laws.BAR:
                ok += 1
            else:
                print(f"C1 miss m={m} new={new} old={old}")
    pred = {
        "bars": {"c1_formula": laws.BAR, "h1_all_on": laws.BAR},
        "c1_formula_check": {"ok": ok, "of": of},
    }
    (HERE / "predictions.json").write_text(json.dumps(pred, indent=2) + "\n")
    print(pred)


if __name__ == "__main__":
    main()
