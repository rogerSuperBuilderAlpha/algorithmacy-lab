"""Score hypotheses H1-H4 from results/family_{M,R}.txt.

python org_frontier/studies/opacity_hidden_state/score.py
"""
import os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))


def load(f):
    rows = []
    for line in open(os.path.join(HERE, "results", f"family_{f}.txt")):
        p = line.split()
        if len(p) == 6 and p[0].isdigit():
            rows.append(dict(t=int(p[0]), opaque=p[1] == "1", vis=float(p[2]), full=float(p[3]), cx=p[4],
                             gate=p[5] == "1"))
    return rows


for f in ("M", "R"):
    r = load(f)
    tr = [x for x in r if not x["opaque"]]
    op = [x for x in r if x["opaque"]]
    print(f"== family {f}: {len(r)} rules, {len(tr)} transparent, {len(op)} opaque")
    g = sum(x["gate"] for x in tr)
    print(f"H1 gate: {g}/{len(tr)} transparent rules match the 3-node triad -> {'SUPPORTED' if g == len(tr) else 'REFUTED'}")
    mt, mo = median(x["vis"] for x in tr), median(x["vis"] for x in op)
    print(f"H2 median visible phi: transparent {mt:.6f}, opaque {mo:.6f} -> {'SUPPORTED' if mo < mt else 'REFUTED'}")
    print(f"   mean visible phi: transparent {sum(x['vis'] for x in tr)/len(tr):.6f}, opaque {sum(x['vis'] for x in op)/len(op):.6f}")
    print(f"   opaque with visible phi > 0: {sum(x['vis'] > 1e-6 for x in op)}/{len(op)}; transparent: {sum(x['vis'] > 1e-6 for x in tr)}/{len(tr)}")
    nz = [x for x in op if x["full"] > 1e-6]
    moved = [x for x in nz if "H" in x["cx"] and not ("W" in x["cx"] and "C" in x["cx"])]
    frac = len(moved) / len(nz) if nz else 0
    print(f"H3 complex holds H and drops a party: {len(moved)}/{len(nz)} = {frac:.4f} -> {'SUPPORTED' if frac >= 0.25 else 'REFUTED'}")
    cxs = {}
    for x in nz:
        cxs[x["cx"]] = cxs.get(x["cx"], 0) + 1
    print("   complex sets (opaque, nonzero): " + ", ".join(f"{k}:{v}" for k, v in sorted(cxs.items(), key=lambda kv: -kv[1])))
    gt = sum(x["full"] > x["vis"] + 1e-6 for x in op)
    print(f"H4 full phi > visible phi: {gt}/{len(op)} = {gt/len(op):.4f} -> {'SUPPORTED' if gt / len(op) >= 0.5 else 'REFUTED'}")
    lt = sum(x["full"] < x["vis"] - 1e-6 for x in op)
    print(f"   full < visible: {lt}/{len(op)}")
