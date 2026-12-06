"""Post-hoc (after seeing results.json; not pre-registered): the all-yes top state follows min(1, R (1 - a)^n).

R = number of groups of parties that cannot settle the vote (`abstention_factor.law`). Top state = S yes, every party yes.
Run: python org_frontier/studies/abstention_floor_rule/posthoc.py --write
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.abstention_factor.run import law  # noqa: E402
from org_frontier.studies.abstention_floor_rule.run import HERE, RULES, TOL  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.loads((HERE / "results" / "results.json").read_text())
    pa = json.loads((HERE / "results" / "phase_a.json").read_text())
    top0 = {r["form"]: {tuple(s["state"]): s["phi"] for s in r["states"]} for r in pa["detail"]}
    am0 = {r["form"]: [tuple(x) for x in r["argmax_states"]] for r in pa["detail"]}
    by = {}
    for d in res["detail"]:
        by.setdefault(d["form"], {})[d["a"]] = d
    rows, whole_rows = [], []
    for name, (w, q) in RULES.items():
        n = len(w)
        top = tuple([1] * (n + 1))
        floor = tuple([0] + [1] * n)
        R = law(w, q)
        phi0 = top0[name][top]
        for a in (0.1, 0.2, 0.3, 0.4):
            d = by[name][a]
            st = {tuple(s["state"]): s["phi"] for s in d["states"]}
            pred = phi0 * min(1.0, R * (1 - a) ** n)
            rows.append(dict(form=name, n=n, R=R, a=a, cls=d["cls"], top_phi=st[top], predicted=pred,
                             hit=abs(st[top] - pred) <= TOL * max(1.0, abs(pred))))
            if top in am0[name] or floor in am0[name]:
                p2 = max(pred, st[floor])
                whole_rows.append(dict(form=name, a=a, whole=d["whole_phi"], predicted=p2,
                                       hit=abs(d["whole_phi"] - p2) <= TOL * max(1.0, abs(p2))))
    half = []
    for name in RULES:
        n = len(RULES[name][0])
        d = by[name][0.5]
        fl = {tuple(x["state"]): x["phi"] for x in d["states"]}[tuple([0] + [1] * n)]
        half.append(dict(form=name, whole=d["whole_phi"], floor=fl, equal=abs(d["whole_phi"] - fl) <= TOL))
    print(f"a = 0.5: whole equals the floor state's phi in {sum(h['equal'] for h in half)} of {len(half)} rules")
    nontrivial = [r for r in whole_rows if r["form"] in {k for k in RULES if am0[k] and tuple([0] + [1] * len(RULES[k][0])) not in am0[k]}]
    print(f"nontrivial (floor not a strongest state at a = 0): {sum(r['hit'] for r in nontrivial)} of {len(nontrivial)}")
    for r in rows:
        print(f"{r['form']:<8} R={r['R']:<2} a={r['a']} top_phi={r['top_phi']:.9f} pred={r['predicted']:.9f} {'hit' if r['hit'] else 'MISS'}")
    print(f"top-state formula: {sum(r['hit'] for r in rows)} of {len(rows)}")
    print(f"whole = max(top formula, floor): {sum(r['hit'] for r in whole_rows)} of {len(whole_rows)}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(dict(top_rows=rows, whole_rows=whole_rows, half=half), indent=1) + "\n")


if __name__ == "__main__":
    main()
