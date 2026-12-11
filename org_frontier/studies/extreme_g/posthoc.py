"""Post-hoc look at extreme_g results (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/extreme_g/posthoc.py [--write]
Reads results/results.json and results/explore.json only; no PyPhi.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.load(open(HERE / "results" / "results.json"))
    ex = json.load(open(HERE / "results" / "explore.json"))
    g = {(c["eta"], round(c["eps"], 6)): c["g"] for c in res["cases"] if c["form"] == "OR3"}
    g.update({(0.2, round(c["eps"], 6)): c["g"] for c in ex if c["form"] == "OR3"})
    decreasing = [dict(x=r["x"], g_by_eta=r["g_by_eta"],
                       ok=r["g_by_eta"]["0.1"] > r["g_by_eta"]["0.2"] > r["g_by_eta"]["0.3"]) for r in res["h2_rows"]]
    ratios = []
    for k in (1.2, 1.5):
        vals = {eta: g.get((eta, round(k * eta, 6))) for eta in (0.1, 0.2, 0.3)}
        ratios.append(dict(eps_over_eta=k, g_by_eta={str(a): b for a, b in vals.items()},
                           spread=max(vals.values()) - min(vals.values())))
    out = dict(g_decreases_with_eta_at_every_x=sum(r["ok"] for r in decreasing), n_x=len(decreasing),
               max_h2_spread=max(r["spread"] for r in res["h2_rows"]), eps_over_eta_tests=ratios)
    print(f"g falls as eta rises at {out['g_decreases_with_eta_at_every_x']} of {out['n_x']} matched x; "
          f"largest spread {out['max_h2_spread']:.6f}")
    for r in ratios:
        print(f"eps = {r['eps_over_eta']} eta: " + ", ".join(f"eta={k}: {v:.6f}" for k, v in r["g_by_eta"].items())
              + f" (spread {r['spread']:.6f})")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
