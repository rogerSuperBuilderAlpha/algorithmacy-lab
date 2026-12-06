"""Read the cut values of each listener isolation (outputs only, inputs only, both).

Run from the repo root: python org_frontier/studies/listener_cut_values/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md (commit c71e0617). Builds on listener_cost_derivation.
"""
import argparse
import json
import math
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from org_frontier.studies.listener_cost_derivation import run as lcd  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

LOG = math.log2(4 / 3)
SYSTEMS = {"Sa": (("AND", "OR", "XNOR"), False), "Sb": (("OR3", "AND", "AND"), True)}
EXPECT = {"Sa": {"E1": 2.0, "E2": LOG, "E3": 1.0}, "Sb": {"E1": math.log2(8 / 7), "E2": 2.0, "E3": 2.0, "E4": 1.0}}


def isolations(key):
    names, copy = SYSTEMS[key]
    sub, labels, n = lcd.build(names, copy)
    state = new_big_phi.system_intrinsic_information(sub)
    out = {}
    for p in new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels):
        parts = [tuple(q) for q in p.parts]
        if len(parts) != 2:
            continue
        single = [q for q in parts if len(q) == 1 and labels[q[0]].startswith("E")]
        if len(single) != 1:
            continue
        e = single[0][0]
        cm = p.cut_matrix(n)
        kind = ("outputs" if cm[e, :].sum() > 0 else "") + ("inputs" if cm[:, e].sum() > 0 else "")
        r = new_big_phi.evaluate_partition(p, sub, state)
        out.setdefault(labels[e], []).append(dict(kind=kind, raw=float(r.phi), cause=float(r.cause.phi), effect=float(r.effect.phi), cut_links=int(cm.sum())))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return
    res = {k: isolations(k) for k in SYSTEMS}
    h1 = h2 = h3 = h4 = True
    for k, d in res.items():
        for e, rows in sorted(d.items()):
            by = {}
            for r in rows:
                by.setdefault(r["kind"], []).append(r)
            print(f"{k} {e}: " + "; ".join(f"{kind}: n={len(v)} raw={[round(x['raw'], 6) for x in v]} cause={[round(x['cause'], 6) for x in v]} effect={[round(x['effect'], 6) for x in v]}" for kind, v in sorted(by.items())), flush=True)
            h4 &= all(len(by.get(kd, [])) == 1 for kd in ("outputs", "inputs", "outputsinputs"))
            if not h4:
                continue
            o, i, b = by["outputs"][0], by["inputs"][0], by["outputsinputs"][0]
            h1 &= all(abs(o[x] - 1.0) < 1e-6 for x in ("raw", "cause", "effect"))
            h2 &= abs(i["raw"] - EXPECT[k][e]) < 1e-6
            h3 &= abs(b["raw"] - (o["raw"] + i["raw"])) < 1e-6
    scores = {"H1": h1, "H2": h2, "H3": h3, "H4": h4}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, systems=res), indent=1) + "\n")


if __name__ == "__main__":
    main()
