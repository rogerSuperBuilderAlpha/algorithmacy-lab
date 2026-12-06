"""Platforms that read each other: six forms, with a no-mutual-read baseline as control.

Run from the repo root: python org_frontier/studies/platforms_read_each_other/run.py [--quick] [--write]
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
OPS = {"AND": lambda *v: int(all(v)), "OR": lambda *v: int(any(v))}
SHARED = {"AND": lambda s: s[0] & s[1], "OR": lambda s: s[0] | s[1], "XOR": lambda s: s[0] ^ s[1]}
BASELINE = {("AND", "AND"): 2.0, ("OR", "OR"): 2.0, ("AND", "OR"): 0.0, ("OR", "AND"): 0.0,
            ("AND", "XOR"): 0.0, ("OR", "XOR"): 1.0}
QUICK = (("AND", "AND"), ("OR", "XOR"))


def rules_for(op, sh, mutual):
    f = OPS[op]
    if mutual:
        p1, p2 = (lambda s: f(s[2], s[3], s[1])), (lambda s: f(s[3], s[4], s[0]))
    else:
        p1, p2 = (lambda s: f(s[2], s[3])), (lambda s: f(s[3], s[4]))
    return [p1, p2, lambda s: s[0], SHARED[sh], lambda s: s[1]]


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
    print(f"{x['op']:<3} {x['shared']:<3} mutual={'Y' if x['mutual'] else 'N'} states={x['n_states']:<2} "
          f"whole={x['whole_phi']:.6f} top={x['top']:.6f} top_states={x['n_top_states']} "
          f"full_bound={'Y' if x['full_bound'] else 'N'} pooled_ties={ties or '-'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = analyse([lambda s: s[1], lambda s: s[0] & s[2], lambda s: s[1]], ("W", "S", "C"))
    if abs(c["whole_phi"] - 2.0) > 1e-6:
        raise SystemExit(f"control failed: triad whole Φ {c['whole_phi']}")
    print(f"C1 conjunctive triad whole Φ={c['whole_phi']:.6f}: PASS")
    cases = QUICK if args.quick else list(BASELINE)
    rows = []
    for op, sh in cases:
        for mutual in (False, True):
            rows.append(dict(op=op, shared=sh, mutual=mutual, **analyse(rules_for(op, sh, mutual), LABELS)))
    base = {(x["op"], x["shared"]): x for x in rows if not x["mutual"]}
    bad = [k for k in base if abs(base[k]["whole_phi"] - BASELINE[k]) > 1e-6]
    if bad:
        raise SystemExit(f"control failed: baseline differs from multihoming_platforms for {bad}")
    print("C2 no-mutual-read baseline reproduces multihoming_platforms whole Φ:", "PASS")
    for x in rows:
        show(x)
    if args.quick:
        return
    g = {(x["op"], x["shared"]): x for x in rows if x["mutual"]}
    scores = {
        "H1": g[("AND", "AND")]["whole_phi"] > 2.0 + 1e-6 and g[("AND", "AND")]["full_bound"],
        "H2": abs(g[("OR", "OR")]["whole_phi"] - g[("AND", "AND")]["whole_phi"]) < 1e-6,
        "H3": g[("AND", "OR")]["whole_phi"] < 1e-6 and g[("OR", "AND")]["whole_phi"] < 1e-6,
        "H4": g[("OR", "XOR")]["whole_phi"] > 1e-6 and g[("AND", "XOR")]["whole_phi"] < 1e-6,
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
