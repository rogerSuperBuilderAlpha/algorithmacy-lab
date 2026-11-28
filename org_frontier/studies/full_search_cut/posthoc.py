"""Post-hoc (written after the run, labelled as such): re-predict the full-search cut set from the link rule using the cause and effect states PyPhi
actually specified in each cell (stored by run.py), instead of my tie-rule pick. Needs results/results.json. No PyPhi call."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from org_frontier.studies.full_search_cut.laws import TIE, informations  # noqa: E402
from org_frontier.studies.system_phi_any_state.laws import link_values, pyphi_order  # noqa: E402

R = json.loads((Path(__file__).parent / "results" / "results.json").read_text())
PRED = json.loads((Path(__file__).parent / "predictions.json").read_text())["cells"]
orders, tot, ok, split, out = {}, 0, 0, 0, []
for r in R["rows"]:
    if r["part"] != "A":
        continue
    m, k, p, q = r["m"], r["k"], r["p"], r["q"]
    x = tuple(int(c) for c in r["x"])
    n = m + 1
    orders.setdefault(n, pyphi_order(n))
    c, e = tuple(int(v) for v in r["c_star"]), tuple(int(v) for v in r["e_star"])
    _, _, D = informations(m, k, p, q, x)
    rows = []
    for bits in orders[n]:
        Eh = tuple(j for j in range(1, n) if bits[j])
        S = tuple(j for j in range(1, n) if bits[j * n])
        cv, ev = (0.0, 0.0) if not Eh and not S else link_values(m, k, p, q, x, c, e, D, Eh, S)
        phi = min(cv, ev)
        rows.append((phi / sum(bits), phi, "".join(map(str, bits))))
    low = min(t[0] for t in rows)
    near = [t for t in rows if t[0] - low <= TIE]
    top = max(t[1] for t in near)
    pred = sorted(t[2] for t in near if top - t[1] <= TIE)
    tot += 1
    same_state = r["c_star"] == PRED[r["key"]]["c_star"] and r["e_star"] == PRED[r["key"]]["e_star"]
    hit = r["full_cut"] in pred
    ok += hit
    if not same_state:
        split += 1
    out.append(dict(key=r["key"], state_matches_my_pick=same_state, cut_in_set_with_pyphi_states=hit, cut_in_set_with_my_states=r["full_cut"] in PRED[r["key"]]["full_cuts"]))
summary = dict(cells=tot, cut_in_set_with_pyphi_states=ok, cells_where_pyphi_state_differs_from_my_pick=split,
               h2_misses_with_my_states=sum(1 for o in out if not o["cut_in_set_with_my_states"]),
               h2_misses_with_my_states_and_state_differs=sum(1 for o in out if not o["cut_in_set_with_my_states"] and not o["state_matches_my_pick"]),
               state_differs_but_h2_hit=sum(1 for o in out if o["cut_in_set_with_my_states"] and not o["state_matches_my_pick"]))
print(summary)
(Path(__file__).parent / "results" / "posthoc.json").write_text(json.dumps(summary, indent=1))
