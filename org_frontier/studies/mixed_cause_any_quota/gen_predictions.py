"""Write predictions.json for mixed_cause_any_quota. Run from the repo root."""
import json
from pathlib import Path

from org_frontier.studies.mixed_cause_any_quota import laws

HERE = Path(__file__).parent


def main():
    pred = {"bars": {"h1_additivity": laws.BAR}}
    (HERE / "predictions.json").write_text(json.dumps(pred, indent=2) + "\n")
    print(pred)


if __name__ == "__main__":
    main()
