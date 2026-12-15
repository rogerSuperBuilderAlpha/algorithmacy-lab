"""Exploratory (post hoc): per-cut values for the reduced winner's analogue in the dummy table rt3_1e_d0 at eta 0.45, state 0...0."""
import json, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import pyphi
from pyphi import connectivity, new_big_phi
from pyphi.partition import system_partitions
from org_frontier.studies.dummy_min_cut import study as S
d = {x["name"]: x for x in json.loads((Path(__file__).parent / "fresh_sets.json").read_text())["E"]}["rt3_1e_d0"]
res = {}
for label, table, n in (("R", d["red"], d["m"]), ("T", d["table"], d["n"])):
    net, cm = S.net_for(tuple(table), n, 0.45)
    sub = pyphi.Subsystem(net, (0,) * (n + 1), nodes=tuple(range(n + 1)))
    orig = connectivity.is_strong
    connectivity.is_strong = lambda *a, **k: True
    try:
        ss = new_big_phi.system_intrinsic_information(sub)
        rows = []
        for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
            s = new_big_phi.evaluate_partition(p, sub, ss)
            cmat = np.asarray(p.cut_matrix(n + 1))
            rows.append(dict(norm_phi=float(s.normalized_phi), phi=float(s.phi), cause=float(s.cause.phi), effect=float(s.effect.phi), ones=int(cmat.sum()),
                             severed_existing=int((cmat * cm).sum()), cut=[[int(i), int(j)] for i, j in zip(*np.nonzero(cmat))]))
    finally:
        connectivity.is_strong = orig
    rows.sort(key=lambda r: (r["norm_phi"], -r["phi"]))
    res[label] = dict(n_cuts=len(rows), lowest=rows[:4], negatives=[r for r in rows if r["phi"] < -1e-9][:6], n_negative=sum(1 for r in rows if r["phi"] < -1e-9))
    print(label, "cuts", len(rows), "negative-phi cuts", res[label]["n_negative"], flush=True)
    for r in res[label]["negatives"][:4]:
        print("   ", r, flush=True)
json.dump(res, open(Path(__file__).parent / "results" / "exploratory_cuts.json", "w"), indent=1)
