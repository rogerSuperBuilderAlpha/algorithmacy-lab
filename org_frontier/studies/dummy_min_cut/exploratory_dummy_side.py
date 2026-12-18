"""Exploratory (post hoc): is the cut that attains the all-cuts minimum in T always R's attaining cut with the dummy placed on one side?
Reads results/exploratory_allcuts.json. For each of the systems where the all-cuts minimum of T is negative, rebuilds R's cut inside T (R node i -> T node i if i < dummy node else i+1; the dummy node is the voter whose cm row is all zero)
and adds the dummy to the source side (ones in the dummy's row) or to the target side (ones in its column); both leave phi unchanged. Checks that T's cut is one of the two and that it is the one with fewer ones (a tie allows either)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.dummy_min_cut import study as S
HERE = Path(__file__).parent
E = {t["name"]: t for t in json.loads((HERE / "fresh_sets.json").read_text())["E"]}
rows = json.loads((HERE / "results" / "exploratory_allcuts.json").read_text())
neg = [r for r in rows if r["T"]["all_phi"] < -1e-9]
ok = ties = 0
bad = []
out = []
for r in neg:
    d = E[r["name"]]
    cm = S.net_for(tuple(d["table"]), d["n"], 0.45)[1]
    dm = [i for i in range(1, d["n"] + 1) if not cm[i].any()][0]  # the dummy: the voter with no outgoing edge
    mp = lambda i: i if i < dm else i + 1
    rc = [(mp(i), mp(j)) for i, j in r["R"]["all_cut"]]
    src = sorted(set(i for i, j in rc))
    tgt = sorted(set(j for i, j in rc))
    n_nodes = d["n"] + 1
    as_src = sorted(set(rc) | {(dm, j) for j in tgt})
    as_tgt = sorted(set(rc) | {(i, dm) for i in src})
    t = sorted(map(tuple, r["T"]["all_cut"]))
    which = "source" if t == as_src else "target" if t == as_tgt else None
    fewer = "source" if len(as_src) < len(as_tgt) else "target" if len(as_tgt) < len(as_src) else "tie"
    good = which is not None and (fewer == "tie" or which == fewer)
    ok += good
    ties += fewer == "tie"
    if not good:
        bad.append((r["name"], r["state"], t, as_src, as_tgt))
    out.append(dict(name=r["name"], state=r["state"], dummy_side=which, fewer_ones=fewer, ones_T=len(t), ones_R=len(r["R"]["all_cut"]), ok=bool(good)))
print(f"negative systems {len(neg)}: T's attaining cut = R's attaining cut with the dummy added on the side with fewer ones (tie allows either) in {ok}; ties {ties}")
for b in bad:
    print("  not matched", b)
json.dump(out, open(HERE / "results" / "exploratory_dummy_side.json", "w"), indent=1)
