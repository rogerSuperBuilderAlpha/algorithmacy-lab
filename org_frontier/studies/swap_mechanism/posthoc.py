"""POST HOC (not pre-registered), after M1 and M2 held for 0 of 38 pairs.
Checks (a) a sanity case, (b) a per-state mechanism M3: for every renaming p and every reachable state s, the state's own
verdict (does the lowest-index tied state after renaming lie in its binding subset?) is the same for p and for p∘g,
(c) whether the witness states differ. Run from the repo root after run.py --write.
"""
import json
from collections import Counter
from pathlib import Path
import importlib.util

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("sm_run", HERE / "run.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

res = json.loads(R.SRC.read_text())
eps = res["phi_eps"]
by_rep = {c["rep"]: c for c in res["classes"]}
pairs = json.loads((HERE / "results" / "results.json").read_text())["pairs"]


def state_verdicts(fam, p):
    return tuple(min(T, key=lambda c: R.moved(c, p)) in Bs for T, Bs in fam)


out = Counter()
sanity = True
for pr in pairs:
    cls = by_rep[pr["rep"]]
    B, fam = R.analyse(cls, eps)
    g = tuple(pr["g"])
    sanity &= R.m2(fam, R.ID) and R.m1(fam, R.ID)
    per_state = all(state_verdicts(fam, p) == state_verdicts(fam, R.compose(p, g)) for p in R.PERMS)
    out["pairs"] += 1
    out["per_state_invariant_M3"] += per_state
    # state-wise verdict vectors with states permuted as a multiset
    multiset = all(sorted(state_verdicts(fam, p)) == sorted(state_verdicts(fam, R.compose(p, g))) for p in R.PERMS)
    out["multiset_invariant"] += multiset
# (d) look inside the binding states (states with a nonempty binding subset)
for pr in pairs:
    B, fam = R.analyse(by_rep[pr["rep"]], eps)
    g = tuple(pr["g"])
    for T, Bs in fam:
        if not Bs:
            continue
        out["binding_states"] += 1
        out["g_maps_T_to_itself"] += set(R.moved(c, g) for c in T) == set(T)
        out["g_maps_binding_subset_to_itself"] += set(R.moved(c, g) for c in Bs) == set(Bs)
        out["g_fixes_every_binding_choice"] += all(R.moved(c, g) == c for c in Bs)
out["identity_sanity_ok"] = bool(sanity)
(HERE / "results" / "posthoc.json").write_text(json.dumps(dict(out), indent=1) + "\n")
print(json.dumps(dict(out), indent=1))
