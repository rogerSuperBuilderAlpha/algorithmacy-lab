"""Exploratory (post hoc, after H4 was scored): why do 4 of 48 pairs have Phi(T) = 0 while Phi(R) < 0?"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import pyphi
from pyphi import connectivity, new_big_phi
from org_frontier.studies.dummy_min_cut import study as S
E = {d["name"]: d for d in json.loads((Path(__file__).parent / "fresh_sets.json").read_text())["E"]}
out = []
for nm in ("rt3_1e_d0", "rt3_be_d0", "rt3_fe_d3"):
    d = E[nm]
    for label, table, n in (("R", d["red"], d["m"]), ("T", d["table"], d["n"])):
        net, cm = S.net_for(tuple(table), n, 0.45)
        sub = pyphi.Subsystem(net, (0,) * (n + 1), nodes=tuple(range(n + 1)))
        orig = connectivity.is_strong
        if label == "T":
            connectivity.is_strong = lambda *a, **k: True
        try:
            ss = new_big_phi.system_intrinsic_information(sub)
            r = new_big_phi.sia(sub)
        finally:
            connectivity.is_strong = orig
        rec = dict(table=nm, side=label, cause_state=[int(v) for v in ss.cause.state], effect_state=[int(v) for v in ss.effect.state],
                   cause_ii=float(ss.cause.intrinsic_information), effect_ii=float(ss.effect.intrinsic_information), phi=float(r.phi),
                   cause_phi=float(r.cause.phi) if r.cause is not None else None, effect_phi=float(r.effect.phi) if r.effect is not None else None,
                   partition=str(r.partition).replace("\n", " ")[:60])
        out.append(rec)
        print(rec, flush=True)
json.dump(out, open(Path(__file__).parent / "results" / "exploratory_states.json", "w"), indent=1)
