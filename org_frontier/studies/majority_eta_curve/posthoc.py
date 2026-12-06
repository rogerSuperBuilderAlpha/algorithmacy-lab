"""Post-hoc (after results.json; not pre-registered): shape of the MAJ3 curves.

Run: python org_frontier/studies/majority_eta_curve/posthoc.py --write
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
    R = {(c["form"], c["eta"], c["eps"]): c for c in d["cases"]}
    pos = (0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30)
    g = lambda e: e * (1 - e) ** 3  # noqa: E731
    out = dict(
        maj3_eps31_over_g={e: R[("MAJ3", e, 0.31)]["whole_phi"] / g(e) for e in pos},
        maj3_eps_ratio_44_over_31={e: R[("MAJ3", e, 0.44)]["whole_phi"] / R[("MAJ3", e, 0.31)]["whole_phi"] for e in pos},
        maj3_eps44_strongest={e: R[("MAJ3", e, 0.44)]["strongest"] for e in pos},
        maj3_eps31_strongest={e: R[("MAJ3", e, 0.31)]["strongest"] for e in pos},
        maj5_strongest={e: R[("MAJ5", e, 0.31)]["strongest"] for e in (0.0, 0.05, 0.15, 0.25)},
    )
    out["s112_over_g"] = {e: R[("112q2", e, 0.31)]["whole_phi"] / g(e) for e in pos}
    print(json.dumps(out, indent=1))
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
