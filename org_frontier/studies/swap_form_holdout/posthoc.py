"""Post-hoc (after seeing results.json; not pre-registered): the non-extreme votes (Set Q).

For MAJ3 and (1,1,2) q2 the form predicts 0 because W(0, eps) = 0 (no reading noise, whole Phi is 0). This script looks at how
the measured whole Phi depends on eta and eps. Run: python org_frontier/studies/swap_form_holdout/posthoc.py --write
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.loads((HERE / "results" / "results.json").read_text())
    Q = {(p["form_name"], p["eta"], p["eps"]): p for p in res["points"] if p["set"] == "Q"}
    W0 = {(c["form"], c["eps"]): c["whole_phi"] for c in res["cases"] if c["eta"] == 0.0}
    out = {"w0_for_nonextreme": {f"{k[0]}@{k[1]}": v for k, v in W0.items() if k[0] in ("MAJ3", "112q2")}, "eps_ratio": [], "eta_ratio": [], "eta_candidates": []}
    for name in ("MAJ3", "112q2"):
        for eta in (0.05, 0.15):
            r = Q[(name, eta, 0.44)]["whole"] / Q[(name, eta, 0.31)]["whole"]
            out["eps_ratio"].append(dict(form=name, eta=eta, whole_eps44_over_eps31=r))
        for eps in (0.31, 0.44):
            r = Q[(name, 0.15, eps)]["whole"] / Q[(name, 0.05, eps)]["whole"]
            out["eta_ratio"].append(dict(form=name, eps=eps, whole_eta15_over_eta05=r))
    for b in range(0, 7):
        cand = (0.15 / 0.05) * (0.85 / 0.95) ** b
        out["eta_candidates"].append(dict(b=b, eta_times_one_minus_eta_pow_b_ratio=cand))
    for k, v in out.items():
        print(k, json.dumps(v)[:900])
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
