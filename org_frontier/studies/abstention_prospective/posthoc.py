"""Post-hoc look at the prospective abstention results (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/abstention_prospective/posthoc.py [--write]
Reads results/phase_a.json and results/results.json only; no PyPhi.
"""
import argparse
import json
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent
TOL = 1e-9
RULES = {"OR3": ((1, 1, 1), 1), "AND3": ((1, 1, 1), 3), "112q2": ((1, 1, 2), 2), "112q3": ((1, 1, 2), 3),
         "1of4": ((1, 1, 1, 1), 1), "3of4": ((1, 1, 1, 1), 3), "4of4": ((1, 1, 1, 1), 4),
         "1222q4": ((1, 2, 2, 2), 4), "3of5": ((1, 1, 1, 1, 1), 3)}


def law(w, q):
    """R = voter groups too small to settle the vote alone (same definition as abstention_factor)."""
    total, n = sum(w), len(w)
    return sum(1 for k in range(n + 1) for g in combinations(range(n), k)
               if not (sum(w[i] for i in g) >= q or sum(w[i] for i in g) >= total - q + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    pa = json.load(open(HERE / "results" / "phase_a.json"))
    res = json.load(open(HERE / "results" / "results.json"))
    p0 = {r["form"]: {tuple(s["state"]): s["phi"] for s in r["states"]} for r in pa["detail"]}
    by = {(r["form"], r["a"]): r for r in res["detail"]}
    out = {}
    # 1. second curve R (1 - a)^n for the all-yes rules, a <= 0.4
    c2 = []
    for f in ("AND3", "4of4"):
        w, q = RULES[f]
        n, R = len(w), law(w, q)
        for a in (0.1, 0.2, 0.3, 0.4):
            r = by[(f, a)]
            c2.append(dict(form=f, a=a, R=R, ratio=r["ratio"], curve=R * (1 - a) ** n,
                           hit=abs(r["ratio"] - R * (1 - a) ** n) <= TOL))
    out["all_yes_second_curve"] = dict(points=len(c2), hits=sum(x["hit"] for x in c2), rows=c2)
    # 2. all-no rules: where does 1/(1+a^n) stop
    fp = []
    for f in ("OR3", "1of4"):
        n = len(RULES[f][0])
        for a in (0.1, 0.2, 0.3, 0.4, 0.5):
            r = by[(f, a)]
            fp.append(dict(form=f, a=a, ratio=r["ratio"], factor_prime=1 / (1 + a ** n),
                           hit=abs(r["ratio"] - 1 / (1 + a ** n)) <= TOL))
    out["all_no_factor_prime"] = dict(points=len(fp), hits=sum(x["hit"] for x in fp), rows=fp)
    # 3. the state with S = 0 and every party "yes": is its own phi unchanged by abstention?
    inv = []
    for f in RULES:
        n = len(RULES[f][0])
        st = tuple([0] + [1] * n)
        base = p0[f].get(st)
        for a in (0.1, 0.2, 0.3, 0.4, 0.5):
            now = {tuple(s["state"]): s["phi"] for s in by[(f, a)]["states"]}.get(st)
            if base is not None and now is not None:
                inv.append(dict(form=f, a=a, same=abs(now - base) <= TOL))
    out["s0_all_yes_state_unchanged"] = dict(points=len(inv), same=sum(x["same"] for x in inv),
                                             rules=sorted({x["form"] for x in inv}))
    # 4. unscored rules whose ratio is exactly 1 / below 1 / above 1
    un = {}
    for f in RULES:
        rows = [by[(f, a)] for a in (0.1, 0.2, 0.3, 0.4, 0.5)]
        if rows[0]["predicted"] is None and not rows[0]["degenerate"]:
            un[f] = [round(r["ratio"], 6) for r in rows]
    out["unscored_ratios"] = un
    out["above_one"] = [dict(form=r["form"], a=r["a"], ratio=r["ratio"]) for r in res["detail"]
                        if r["ratio"] is not None and r["ratio"] > 1 + TOL]
    out["degenerate_rules"] = sorted({r["form"] for r in res["detail"] if r["degenerate"]})
    for k, v in out.items():
        if isinstance(v, dict) and "points" in v:
            print(f"{k}: {v.get('hits', v.get('same'))} of {v['points']}")
        else:
            print(f"{k}: {v}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
