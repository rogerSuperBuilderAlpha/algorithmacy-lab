"""Post-hoc tabulation (found after H1-H6 were scored; descriptions, not tests).

Run from the repo root: python org_frontier/studies/unanimity_insensitive/posthoc.py [--write]
"""
import itertools, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "org_frontier" / "studies" / "lockstep_four_parties"))
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("ui_run", HERE / "run.py")
ui_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui_run)
E = 1e-9


def sides(h, n):
    z, o = tuple([0] * n), tuple([1] * n)
    lo = all(h[z] == h[tuple(1 if m == i else 0 for m in range(n))] for i in range(n))
    hi = all(h[o] == h[tuple(0 if m == i else 1 for m in range(n))] for i in range(n))
    return lo, hi


out = {}
# five-party sample
res = json.loads((HERE / "results" / "results.json").read_text())["rows"]
five = {}
for r in res:
    key = "table" if r["kind"] == "table" else ("count_ui" if r["ui"] else "count_other")
    five.setdefault(key, []).append(r)
out["five_party_sample"] = {k: dict(n=len(v), bind_some=sum(r["phi_some"] > E for r in v),
                                    bind_every=sum(r["phi_every"] > E for r in v),
                                    bind_default=sum(r["phi_default"] > E for r in v)) for k, v in five.items()}
one_sided = [r for r in five["count_other"] if r["h"][0] == r["h"][1] or r["h"][-2] == r["h"][-1]]
out["five_party_one_sided_count_only"] = dict(n=len(one_sided), bind_some=sum(r["phi_some"] > E for r in one_sided))
out["five_party_binding_phi_some"] = sorted(round(r["phi_some"], 6) for r in res if r["phi_some"] > E)
out["five_party_tie_dependent"] = [dict(h=r["h"], phi_some=round(r["phi_some"], 6), phi_every=round(r["phi_every"], 6),
                                        phi_default=round(r["phi_default"], 6))
                                   for r in five["count_other"] if (r["phi_some"] > E) != (r["phi_every"] > E)]
# three parties (stored, in-sample)
r3 = json.loads((ROOT / "org_frontier/studies/lockstep_three_parties/results/results.json").read_text())["rows"]
ins3 = list(itertools.product((0, 1), repeat=3))
c3 = {}
for r in r3:
    h = dict(zip(ins3, r["h"]))
    lo, hi = sides(h, 3)
    k = "both" if lo and hi else ("one" if lo or hi else "neither")
    t = c3.setdefault(k, [0, 0])
    t[0] += 1
    t[1] += r["phi_some"] > E
out["three_party_stored"] = {k: dict(tables=v[0], bind_some=v[1]) for k, v in c3.items()}
# four parties (stored, in-sample)
r4 = json.loads((ROOT / "org_frontier/studies/lockstep_four_parties/results/results.json").read_text())["rows"]
import run as L4  # noqa: E402
ins4 = L4.INS
c4 = {}
for r in r4:
    h = dict(zip(ins4, L4.to_bits(r["rep"])))
    lo, hi = sides(h, 4)
    k = "both" if lo and hi else ("one" if lo or hi else "neither")
    t = c4.setdefault(k, [0, 0, 0])
    t[0] += r["size"]
    t[1] += r["size"] * (r["phi_some"] > E)
    t[2] += r["size"] * (r["phi_every"] > E)
out["four_party_stored"] = {k: dict(tables=v[0], bind_some=v[1], bind_every=v[2]) for k, v in c4.items()}
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
