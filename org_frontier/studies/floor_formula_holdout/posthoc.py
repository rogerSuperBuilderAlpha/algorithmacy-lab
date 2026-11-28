"""Post-hoc (after seeing results.json; not pre-registered): where the all-yes formula holds.

Splits the 104 scored points (a = 0.1 .. 0.4) by whether the all-yes state is one of the strongest states at a = 0.
Run: python org_frontier/studies/floor_formula_holdout/posthoc.py --write
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent
TOL = 1e-9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    sw = json.loads((HERE / "results" / "sweep.json").read_text())["detail"]
    res = json.loads((HERE / "results" / "results.json").read_text())
    by = {(r["form"], r["eta"], r["a"]): r for r in sw}
    led, notled, rows = [], [], []
    for p in res["points"]:
        if p["a"] > 0.4:
            continue
        n = p["n"]
        top0 = [1] * (n + 1)
        r0 = by[(p["form"], p["eta"], 0.0)]
        is_led = top0 in r0["argmax_states"]
        t0 = [s["phi"] for s in r0["states"] if s["state"] == top0][0]
        flat = abs(p["top"] - t0) <= TOL * max(1.0, abs(t0))
        formula_falls = p["formula"] < t0 - TOL * max(1.0, abs(t0))
        row = dict(form=p["form"], eta=p["eta"], a=p["a"], top_led=is_led, top=p["top"], top0=t0, formula=p["formula"],
                   hit=p["top_hit"], flat=flat, formula_falls=formula_falls)
        rows.append(row)
        (led if is_led else notled).append(row)
    nf = [r for r in notled if r["formula_falls"]]
    out = dict(
        led_points=len(led), led_hits=sum(r["hit"] for r in led),
        notled_points=len(notled), notled_hits=sum(r["hit"] for r in notled),
        notled_formula_falls=len(nf), notled_formula_falls_but_flat=sum(r["flat"] for r in nf),
        notled_formula_falls_and_hit=sum(r["hit"] for r in nf),
        notled_formula_flat=len(notled) - len(nf), notled_formula_flat_hits=sum(r["hit"] for r in notled if not r["formula_falls"]))
    allno = {a: [x["phi"] for x in by[("11223q6", 0.1, a)]["states"] if x["state"] == [1, 0, 0, 0, 0, 0]][0] for a in (0.0, 0.1, 0.2, 0.3, 0.4)}
    out["allno_11223q6_eta0.1"] = allno
    other_half = {}
    for r in sw:
        if r["a"] == 0.5 and [1] * (r["n"] + 1) not in by[(r["form"], r["eta"], 0.0)]["argmax_states"] and \
                [0] + [1] * r["n"] not in by[(r["form"], r["eta"], 0.0)]["argmax_states"] and by[(r["form"], r["eta"], 0.0)]["whole_phi"] > 0:
            other_half[f"{r['form']}@{r['eta']}"] = r["whole_phi"] / by[(r["form"], r["eta"], 0.0)]["whole_phi"]
    out["whole_ratio_a0.5_for_rules_without_top_or_floor_strongest"] = other_half
    oth = sorted({k for k in other_half})
    pts = []
    for key in oth:
        f, e = key.split("@"); e = float(e)
        w0 = by[(f, e, 0.0)]["whole_phi"]
        n = by[(f, e, 0.0)]["n"]
        for a in (0.1, 0.2, 0.3, 0.4, 0.5):
            pr = w0 / (1 + a ** n)
            wa = by[(f, e, a)]["whole_phi"]
            pts.append(dict(form=f, eta=e, a=a, whole=wa, predicted=pr, hit=abs(wa - pr) <= 1e-9 * max(1.0, abs(pr))))
    out["whole_equals_whole0_over_1_plus_a_n"] = f"{sum(p['hit'] for p in pts)}/{len(pts)}"
    # same test on rules where the formula does not apply (top or floor strongest), for contrast
    ctr = []
    for r in sw:
        k = (r["form"], r["eta"])
        am = by[(r["form"], r["eta"], 0.0)]["argmax_states"]
        w0 = by[(r["form"], r["eta"], 0.0)]["whole_phi"]
        if r["a"] > 0 and w0 > 0 and f"{k[0]}@{k[1]}" not in other_half:
            pr = w0 / (1 + r["a"] ** r["n"])
            ctr.append(abs(r["whole_phi"] - pr) <= 1e-9 * max(1.0, abs(pr)))
    out["same_test_on_other_rules_for_contrast"] = f"{sum(ctr)}/{len(ctr)}"
    out["_whole_ratio_points"] = pts
    nneg = sum(1 for r in sw for x in r["states"] if x["phi"] < -1e-12)
    out["states_with_negative_raw_phi"] = nneg
    out["states_total"] = sum(len(r["states"]) for r in sw)
    for k, v in out.items():
        if not k.startswith("_"):
            print(k, v)
    for r in nf:
        print(f"  {r['form']:<8} eta={r['eta']} a={r['a']} top0={r['top0']:.3e} top={r['top']:.3e} formula={r['formula']:.3e} {'flat' if r['flat'] else 'moved'} {'hit' if r['hit'] else 'miss'}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(dict(summary={k: v for k, v in out.items() if not k.startswith("_")}, whole_ratio_points=out["_whole_ratio_points"], rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
