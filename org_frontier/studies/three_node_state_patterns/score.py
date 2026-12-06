"""Score hypotheses.md from results/results.json. Run: python org_frontier/studies/three_node_state_patterns/score.py [--write]"""
import itertools, json, sys
from pathlib import Path

HERE = Path(__file__).parent
PERMS = list(itertools.permutations(range(3)))
R = json.loads((HERE / "results" / "results.json").read_text())


def cls(v):
    if len(set(v)) == 1:
        return "constant"
    for a, b in itertools.permutations(range(3), 2):
        if all(v[i] == (p[a] < p[b]) for i, p in enumerate(PERMS)):
            return "pair"
    for a in range(3):
        for j in range(3):
            if all(v[i] == (p[a] == j) for i, p in enumerate(PERMS)) or all(v[i] != (p[a] == j) for i, p in enumerate(PERMS)):
                return "position"
    return "other"


ok = [r for r in R["records"] if not r["effect_ties"]]
sens = [r for r in ok if len(set(r["verdict"])) > 1]
nonconst, in_classes = 0, 0
glob_other, glob_other_two_states, one_state, one_state_ok = [], 0, 0, 0
for r in sens:
    sc = [cls(s["v"]) for s in r["states"]]
    r["_nc"] = [c for c in sc if c != "constant"]
    for c in r["_nc"]:
        nonconst += 1
        in_classes += c in ("pair", "position")
    g = cls(r["verdict"])
    if g == "other":
        glob_other.append((r["seed"], r["k"]))
        glob_other_two_states += len(r["_nc"]) >= 2
    if len(r["_nc"]) == 1:
        one_state += 1
        one_state_ok += g in ("pair", "position")
r582 = [r for r in sens if r["seed"] == "A" and r["k"] == 582]
out = dict(
    n_sensitive_A=sum(r["seed"] == "A" for r in sens), n_sensitive_B=sum(r["seed"] == "B" for r in sens),
    n_effect_tie_networks=len(R["records"]) - len(ok),
    h1_nonconstant_state_patterns=nonconst, h1_pair_or_position=in_classes,
    h1_share=round(in_classes / nonconst, 4) if nonconst else None,
    h2_582_state_classes=[cls(s["v"]) for s in r582[0]["states"]] if r582 else None,
    h3_global_other=glob_other, h3_with_two_nonconstant_states=glob_other_two_states,
    h4_one_nonconstant_state=one_state, h4_global_pair_or_position=one_state_ok,
    state_pattern_other=[(r["seed"], r["k"]) for r in sens if "other" in [cls(s["v"]) for s in r["states"]]],
    seconds=R["seconds"],
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
