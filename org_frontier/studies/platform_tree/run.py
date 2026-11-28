"""Platform tree: a root platform answering leaves only through two middle platforms, eight forms.

Run from the repo root: python org_frontier/studies/platform_tree/run.py [--quick] [--write]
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

LABELS = ("R", "M1", "M2", "L1", "L2")
OPS = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b}
QUICK = (("AND", "AND", "answered"), ("AND", "AND", "keep"))


def rules_for(op_r, op_m, leaf):
    fr, fm = OPS[op_r], OPS[op_m]
    ls = (lambda s: s[1], lambda s: s[2]) if leaf == "answered" else (lambda s: s[3], lambda s: s[4])
    return [lambda s: fr(s[1], s[2]), lambda s: fm(s[0], s[3]), lambda s: fm(s[0], s[4]), ls[0], ls[1]]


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
    print(f"{x['op_r']:<3} {x['op_m']:<3} {x['leaf']:<8} states={x['n_states']:<2} whole={x['whole_phi']:.6f} top={x['top']:.6f} "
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
    hub = analyse([lambda s: s[1] & s[2] & s[3] & s[4]] + [lambda s: s[0]] * 4, ("P", "A1", "A2", "A3", "A4"))
    if abs(hub["whole_phi"] - 4.0) > 1e-6:
        raise SystemExit(f"control failed: four-party AND hub whole Φ {hub['whole_phi']}")
    print(f"C2 flat four-party AND hub whole Φ={hub['whole_phi']:.6f}: PASS")
    cases = QUICK if args.quick else [(r, m, l) for r in OPS for m in OPS for l in ("answered", "keep")]
    rows = [dict(op_r=r, op_m=m, leaf=l, **analyse(rules_for(r, m, l), LABELS)) for r, m, l in cases]
    for x in rows:
        show(x)
    if args.quick:
        return
    g = {(x["op_r"], x["op_m"], x["leaf"]): x for x in rows}
    scores = {
        "H1": abs(g[("AND", "AND", "answered")]["whole_phi"] - 2.0) < 1e-6 and g[("AND", "AND", "answered")]["full_bound"],
        "H2": abs(g[("OR", "OR", "answered")]["whole_phi"] - 2.0) < 1e-6 and g[("OR", "OR", "answered")]["full_bound"],
        "H3": all(g[k]["whole_phi"] < 1e-6 for k in (("AND", "OR", "answered"), ("OR", "AND", "answered"))),
        "H4": all(g[(o, o, "keep")]["whole_phi"] < 1e-6 and abs(g[(o, o, "keep")]["top"] - 2.0) < 1e-6
                  and not any("L" in t for t in g[(o, o, "keep")]["pooled_ties"]) for o in OPS),
        "H5": g[("AND", "AND", "answered")]["whole_phi"] < hub["whole_phi"] - 1e-6,
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    # Post hoc (found after H1-H5 were scored): the answered tree is the multihoming_platforms graph relabelled.
    # Tree (R, M1, M2, L1, L2) <-> market (A2, P1, P2, A1, A3); op_m <-> platform rule, op_R <-> shared-party rule.
    iso = {}
    for r in OPS:
        for m in OPS:
            f = OPS[m]
            mk = analyse([lambda s: f(s[2], s[3]), lambda s: f(s[3], s[4]), lambda s: s[0], lambda s: OPS[r](s[0], s[1]),
                          lambda s: s[1]], ("P1", "P2", "A1", "A2", "A3"))
            tr = g[(r, m, "answered")]
            iso[f"R:{r} M:{m}"] = dict(
                same=all(abs(mk[k] - tr[k]) < 1e-9 for k in ("whole_phi", "top"))
                and (mk["n_states"], mk["n_top_states"], len(mk["pooled_ties"]))
                == (tr["n_states"], tr["n_top_states"], len(tr["pooled_ties"])),
                whole_phi=tr["whole_phi"], top=tr["top"], n_states=tr["n_states"], n_top_states=tr["n_top_states"],
                n_pooled_ties=len(tr["pooled_ties"]))
    print("post hoc isomorphism with the shared-party market (4 answered pairs):",
          "ALL EQUAL" if all(v["same"] for v in iso.values()) else "DIFFER", iso)
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            hub_whole_phi=hub["whole_phi"], post_hoc_isomorphism=iso, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
