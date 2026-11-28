"""Post-hoc (after seeing results.json; not pre-registered): the shape of the switch points.

Run: python org_frontier/studies/swap_switch_point/posthoc.py --write
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    d = json.loads((HERE / "results" / "results.json").read_text())
    sw = {int(k): v for k, v in d["switch"].items()}
    gaps = {f"{n}->{n + 1}": round(sw[n] - sw[n + 1], 6) for n in (3, 4, 5)}
    second = [round(gaps["3->4"] - gaps["4->5"], 6), round(gaps["4->5"] - gaps["5->6"], 6)]
    after = {}
    for n in ("3", "4", "5", "6"):
        s = str(d["switch"][n])
        after[n] = d["quiet_phi"][n][s]
    out = dict(switch=sw, gaps=gaps, second_differences=second, quiet_phi_at_switch=after,
               quiet_phi_at_switch_range=[min(after.values()), max(after.values())])
    print(json.dumps(out, indent=1))
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
