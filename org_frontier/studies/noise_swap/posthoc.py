"""Post-hoc look at the noise_swap results (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/noise_swap/posthoc.py [--write]
Reads results/results.json only; no PyPhi.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent
REL = 1e-9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.load(open(HERE / "results" / "results.json"))
    rows = res["law_rows"]
    out = {}
    down = [r for r in rows if r["eta"] > r["eps"]]  # reading noise larger than flip rate
    up = [r for r in rows if r["eta"] < r["eps"]]
    out["law_when_eta_above_eps"] = dict(points=len(down), hits=sum(r["ok"] for r in down))
    out["law_when_eps_above_eta"] = dict(points=len(up), hits=sum(r["ok"] for r in up),
                                         misses=[dict(form=r["form"], eta=r["eta"], eps=r["eps"], whole=r["whole"],
                                                      predicted=r["predicted"], times=r["whole"] / r["predicted"])
                                                 for r in up if not r["ok"]],
                                         hits_list=[dict(form=r["form"], eta=r["eta"], eps=r["eps"]) for r in up if r["ok"]])
    out["measured_at_least_predicted"] = dict(points=len(rows),
                                              hits=sum(r["whole"] >= r["predicted"] * (1 - REL) for r in rows))
    # symmetric rules vs not: the swapped pair with eps > eta (the first of each pair) against its mirror
    sym = res["sym_rows"]
    out["non_extreme_swapped"] = [dict(form=r["form"], eta=r["eta"], eps=r["eps"], whole=r["whole"],
                                       swapped=r["swapped"], swapped_over=r["swapped"] / r["whole"])
                                  for r in sym if r["form"] in ("MAJ3", "112q2")]
    out["extreme_swap_failures"] = [dict(form=r["form"], eta=r["eta"], eps=r["eps"]) for r in sym
                                    if r["form"] not in ("MAJ3", "112q2") and not r["ok"]]
    for k, v in out.items():
        print(k, ":", v)
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
