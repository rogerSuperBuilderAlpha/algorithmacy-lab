"""Score hypotheses.md from results/results.json. Run from the repo root: python org_frontier/studies/rule_r_beyond_five/score.py [--write]"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

EPS, TOL = 1e-9, 1e-6
R = json.loads((HERE / "results" / "results.json").read_text())
T = {t["profile"]: t for t in R["tables"]}
six = {p: t for p, t in T.items() if t["n"] == 6}
three = {p: t for p, t in T.items() if t["n"] == 3}
binds = lambda t: t["phi_tie_max"] > EPS
fail6 = [p for p in six if not common.rule_r_binds(p)]
pass6 = [p for p in six if common.rule_r_binds(p)]
pairs = [(p, common.flip(p)) for p in six if p <= common.flip(p)]
out = dict(
    n_six=len(six), n_three=len(three),
    h1_r_fail_nonbinding=sum(not binds(six[p]) for p in fail6), h1_n=len(fail6),
    h2_r_pass_binding=sum(binds(six[p]) for p in pass6), h2_n=len(pass6),
    h3_three_matches=sum(binds(t) == common.rule_r_binds(p) for p, t in three.items()), h3_n=len(three),
    h3_three_nonbinders=sorted(p for p, t in three.items() if not binds(t)),
    h4_pairs=len(pairs), h4_equal=sum(abs(six[a]["phi_tie_max"] - six[b]["phi_tie_max"]) <= TOL for a, b in pairs if b in six),
    h5_corners_six=[round(six[p]["phi_tie_max"], 6) for p in common.CORNERS],
    h6_effect_tie_profiles=sum(t["effect_ties"] for t in T.values()),
    h7_seconds=R["seconds"],
    h1_failures=[p for p in fail6 if binds(six[p])], h2_failures=[p for p in pass6 if not binds(six[p])],
    distinct_phi_six_binders=len({round(t["phi_tie_max"], 6) for t in six.values() if binds(t)}),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
