"""Multi-homing: two platforms sharing one party, ten forms, read as tie sets.

Run from the repo root: python org_frontier/studies/multihoming_platforms/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

LABELS = ("P1", "P2", "A1", "A2", "A3")
OPS = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b}
SHARED = {
    "AND": lambda s: s[0] & s[1],
    "OR": lambda s: s[0] | s[1],
    "XOR": lambda s: s[0] ^ s[1],
    "P1only": lambda s: s[0],
    "keep": lambda s: s[3],
}
QUICK = (("AND", "AND"), ("AND", "keep"))


def rules_for(op, sh):
    f = OPS[op]
    return [lambda s: f(s[2], s[3]), lambda s: f(s[3], s[4]), lambda s: s[0], SHARED[sh], lambda s: s[1]]


def analyse(rules, labels):
    n = len(rules)
    tpm = tpm_from_rules(rules, n)
    net = pyphi.Network(tpm, cm=cm_from_rules(rules, n), node_labels=labels)
    full = tuple(range(n))
    states = []
    for index in reachable_states(tpm, n):
        state = tuple((index >> i) & 1 for i in range(n))
        phis = {tuple(s.node_indices): float(new_big_phi.sia(s).phi)
                for s in new_big_phi.reachable_subsystems(net, net.node_indices, state)}
        top = max(phis.values())
        ties = sorted((k for k, v in phis.items() if top > PHI_EPS and top - v <= PHI_EPS),
                      key=lambda k: (len(k), k))
        states.append(dict(state=list(state), top=top, full_phi=phis.get(full, 0.0),
                           ties=["".join(labels[i] for i in k) for k in ties], full_in=full in ties))
    top = max(s["top"] for s in states)
    at_top = [s for s in states if top > PHI_EPS and top - s["top"] <= PHI_EPS]
    pooled = sorted({t for s in at_top for t in s["ties"]}, key=lambda t: (len(t), t))
    return dict(n=n, n_states=len(states), whole_phi=max(s["full_phi"] for s in states), top=top,
                n_top_states=len(at_top), pooled_ties=pooled,
                full_bound=any(s["full_in"] for s in at_top), states=states)


def show(x):
    ties = ",".join(x["pooled_ties"]) if len(x["pooled_ties"]) <= 8 else f"{len(x['pooled_ties'])} subsets"
    print(f"{x['op']:<3} {x['shared']:<6} states={x['n_states']:<2} whole={x['whole_phi']:.6f} top={x['top']:.6f} "
          f"top_states={x['n_top_states']} full_bound={'Y' if x['full_bound'] else 'N'} pooled_ties={ties or '-'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = analyse([lambda s: s[1], lambda s: s[0] & s[2], lambda s: s[1]], ("W", "S", "C"))
    if abs(c["whole_phi"] - 2.0) > 1e-6:
        raise SystemExit(f"control failed: triad whole Φ {c['whole_phi']}")
    print(f"C1 conjunctive triad whole Φ={c['whole_phi']:.6f}: PASS")
    c2 = analyse([lambda s: s[1] & s[2], lambda s: s[0], lambda s: s[0]], ("P", "A1", "A2"))
    if abs(c2["top"] - 2.0) > 1e-6:
        raise SystemExit(f"control failed: AND platform with two answered parties top φ {c2['top']}")
    print(f"C2 single AND platform, two answered parties, top φ={c2['top']:.6f}: PASS")
    cases = QUICK if args.quick else [(op, sh) for op in OPS for sh in SHARED]
    rows = [dict(op=op, shared=sh, **analyse(rules_for(op, sh), LABELS)) for op, sh in cases]
    for x in rows:
        show(x)
    if args.quick:
        return
    g = {(x["op"], x["shared"]): x for x in rows}
    ok = lambda x, w=None, t=None, ties=None, fb=None: (
        (w is None or abs(x["whole_phi"] - w) < 1e-6) and (t is None or abs(x["top"] - t) < 1e-6)
        and (ties is None or x["pooled_ties"] == sorted(ties, key=lambda s: (len(s), s)))
        and (fb is None or x["full_bound"] == fb))
    scores = {
        "H1": ok(g[("AND", "AND")], w=2.0, fb=True),
        "H2": ok(g[("OR", "OR")], w=2.0, fb=True),
        "H3": all(ok(g[(op, "P1only")], w=0.0, t=2.0, ties=["P1A1A2", "P2A3"]) for op in OPS),
        "H4": all(ok(g[(op, "keep")], w=0.0, t=2.0, ties=["P1A1", "P2A3"])
                  and not any("A2" in s for s in g[(op, "keep")]["pooled_ties"]) for op in OPS),
        "H5": all(g[(op, "XOR")]["whole_phi"] >= 1.0 - 1e-6 for op in OPS),
        "H6": ok(g[("AND", "OR")], w=0.0) and ok(g[("OR", "AND")], w=0.0),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
