"""Post-hoc look at the abstention_state_rule results (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/abstention_state_rule/posthoc.py [--write]
Reads results/results.json plus the two earlier studies' stored results; no PyPhi.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent
STUDIES = HERE.parent
TOL = 1e-9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.load(open(HERE / "results" / "results.json"))
    rules, pts = res["rules"], res["points"]
    out = {}
    # 1. which new rules reproduce an old rule's whole Phi(0) AND whole-Phi row (same numbers at every a)
    old = {}
    for r in json.load(open(STUDIES / "abstention_prospective" / "results" / "results.json"))["detail"]:
        old.setdefault(r["form"], {})[r["a"]] = r["whole_phi"]
        old[r["form"]][0.0] = r["phi0"]
    for r in json.load(open(STUDIES / "abstention_factor" / "results" / "results.json"))["detail"]:
        old.setdefault(r["form"], {})[r["a"]] = r["whole_phi"]
    dup = {}
    for name, v in rules.items():
        row = {0.0: v["phi0"], **{p["a"]: p["whole_phi"] for p in pts if p["form"] == name}}
        for o, orow in old.items():
            common = [a for a in row if a in orow]
            if len(common) >= 4 and all(abs(row[a] - orow[a]) <= TOL for a in common):
                dup.setdefault(name, []).append(o)
    out["same_numbers_as_an_earlier_rule"] = dup
    out["distinct_new_rules_among_live"] = sorted(n for n, v in rules.items() if v["cls"] != "zero" and n not in dup)
    # 2. extension of H4/H5 to the 'other' rules whose a = 0 maximum includes the S = yes, all-yes state
    ext = []
    for p in pts:
        if p["cls"] == "other" and any(s[0] == 1 and all(s[1:]) for s in rules[p["form"]]["argmax0"]) and p["a"] <= 0.4:
            ext.append(dict(form=p["form"], a=p["a"], ratio=p["ratio"],
                            one_or_curve=min(abs(p["ratio"] - 1), abs(p["ratio"] - p["R"] * (1 - p["a"]) ** p["n"])) <= TOL))
    out["h4_extended_other_rules"] = dict(points=len(ext), hits=sum(x["one_or_curve"] for x in ext), rows=ext)
    fl = [dict(form=p["form"], hit=abs(p["whole_phi"] - p["f0"]) <= TOL) for p in pts
          if p["a"] == 0.5 and p["cls"] in ("yes", "other")]
    out["h5_extended_floor_at_half"] = dict(points=len(fl), hits=sum(x["hit"] for x in fl), rows=fl)
    # 3. all-no and OR-type rules: how far does 1/(1 + a^n) go
    reach = {}
    for name in ("113q1", "1of5", "2of5"):
        reach[name] = [dict(a=p["a"], hit=abs(p["ratio"] - 1 / (1 + p["a"] ** p["n"])) <= TOL) for p in pts if p["form"] == name]
    out["factor_prime_reach"] = reach
    # 4. every point, any class: is whole Phi(a) either f0 or at least f0 (H2 sharpened): at which a does whole == f0 ?
    out["whole_equals_floor"] = sorted({(p["form"], p["a"]) for p in pts if abs(p["whole_phi"] - p["f0"]) <= TOL
                                        and p["cls"] != "tie"})
    out["whole_equals_floor"] = [list(x) for x in out["whole_equals_floor"]]
    # 5. the pre-registered counts again, only for the rules whose numbers are not a copy of an earlier rule
    dset = set(out["distinct_new_rules_among_live"])
    dp = [p for p in pts if p["form"] in dset]
    cnt = dict(
        H1=(sum(abs(p["fa"] - p["f0"]) <= TOL for p in dp), len(dp)),
        H2=(sum(p["whole_phi"] >= p["f0"] - TOL for p in dp), len(dp)),
        H3=(sum(abs(p["ratio"] - 1) <= TOL for p in dp if p["cls"] == "tie"), sum(p["cls"] == "tie" for p in dp)),
        H4=(sum(min(abs(p["ratio"] - 1), abs(p["ratio"] - p["R"] * (1 - p["a"]) ** p["n"])) <= TOL
                for p in dp if p["cls"] == "yes" and p["a"] <= 0.4), sum(p["cls"] == "yes" and p["a"] <= 0.4 for p in dp)),
        H5=(sum(abs(p["whole_phi"] - p["f0"]) <= TOL for p in dp if p["cls"] == "yes" and p["a"] == 0.5),
            sum(p["cls"] == "yes" and p["a"] == 0.5 for p in dp)),
        H6=(sum(abs(p["ratio"] - 1 / (1 + p["a"] ** p["n"])) <= TOL for p in dp if p["cls"] == "no" and p["a"] <= 0.2),
            sum(p["cls"] == "no" and p["a"] <= 0.2 for p in dp)),
        H7_above_one=(sum(p["ratio"] > 1 + TOL for p in dp), len(dp)))
    out["counts_distinct_rules_only"] = {k: dict(hit=h, of=t) for k, (h, t) in cnt.items()}
    ext2 = [x for x in ext if x["form"] in dset]
    out["h4_extended_distinct_only"] = dict(points=len(ext2), hits=sum(x["one_or_curve"] for x in ext2))
    for k, v in out.items():
        print(k, ":", v if not isinstance(v, dict) or "points" not in v else f"{v['hits']} of {v['points']}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
