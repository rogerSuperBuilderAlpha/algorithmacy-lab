"""fixed_point_states: post-hoc analysis (written after the scored run; not pre-registered).

python -m org_frontier.studies.fixed_point_states.posthoc
Reads results/results.json. For every cell: how many states lead to it under the noiseless rule
(its preimages), whether PyPhi's specified effect state is the noiseless next state, and whether its
specified cause state is one of the preimages. Writes results/posthoc.json.
"""

import json
from collections import Counter
from pathlib import Path

from org_frontier.studies.fixed_point_states.run import NAMES, STATES, form_A, form_B, st

TOL = 1e-9
INV = {v: k for k, v in NAMES.items()}


def rule_of(form):
    p = form.split()
    if p[0] == "A":
        return form_A(INV[p[1][2:]], int(p[2][3:]), int(p[3][3:]))
    return form_B(INV[p[1][2:]], INV[p[2][2:]])


def main():
    here = Path(__file__).parent / "results"
    R = json.loads((here / "results.json").read_text())
    out = {}
    for part in ("partA", "partB"):
        rows = []
        for r in R[part]:
            rule = rule_of(r["form"])
            pre = {}
            for s in STATES:
                pre.setdefault(st(rule(s)), []).append(st(s))
            for s in STATES:
                k, c = st(s), r["cells"][st(s)]
                rows.append(dict(pos=c["phi"] > TOL, npre=len(pre.get(k, [])), binds=bool(r["positive"]),
                                 eff_next=c["effect"] == st(rule(s)), cause_pre=c["cause"] in pre.get(k, [])))
        pos = [x for x in rows if x["pos"]]
        unreach = [x for x in rows if x["npre"] == 0]
        bind = [x for x in rows if x["binds"]]
        res = dict(
            cells=len(rows), positive=len(pos), binder_cells=len(bind),
            unreachable_cells=len(unreach), unreachable_positive=sum(x["pos"] for x in unreach),
            positive_with_preimage=sum(x["npre"] > 0 for x in pos),
            positive_cause_is_preimage=sum(x["cause_pre"] for x in pos),
            effect_is_next_state=sum(x["eff_next"] for x in rows),
            binders_by_preimages={str(n): dict(positive=sum(x["pos"] for x in bind if x["npre"] == n),
                                              total=sum(1 for x in bind if x["npre"] == n))
                                  for n in sorted(Counter(x["npre"] for x in bind))})
        out[part] = res
        print(f"{part}: cells={res['cells']} positive={res['positive']} binder cells={res['binder_cells']}")
        print(f"  unreachable cells (no preimage)={res['unreachable_cells']} of which positive={res['unreachable_positive']}")
        print(f"  positive cells with a preimage={res['positive_with_preimage']}/{res['positive']}; "
              f"specified cause is a preimage={res['positive_cause_is_preimage']}/{res['positive']}")
        print(f"  specified effect = noiseless next state in {res['effect_is_next_state']}/{res['cells']} cells")
        print("  binder cells by number of preimages (positive/total): "
              + ", ".join(f"{n}: {v['positive']}/{v['total']}" for n, v in res["binders_by_preimages"].items()))
    (here / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
