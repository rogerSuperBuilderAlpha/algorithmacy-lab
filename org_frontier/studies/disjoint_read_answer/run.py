"""Disjoint read and answer sets: one platform, five parties, nine forms.

Run from the repo root: python org_frontier/studies/disjoint_read_answer/run.py [--quick] [--write]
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

LABELS = ("P", "A1", "A2", "A3", "A4", "A5")
FORMS = {
    "F1": ("AND", (1, 2, 3), (3, 4, 5)),
    "F2": ("AND", (1, 2, 3, 4), (2, 3, 4, 5)),
    "F3": ("AND", (1, 2, 3, 4, 5), (1, 2, 3, 4, 5)),
    "F4": ("AND", (1, 2), (3, 4, 5)),
    "F5": ("AND", (1, 2, 3, 4, 5), (1, 2, 3, 4)),
    "F6": ("AND", (1, 2, 3, 4), (1, 2, 3, 4, 5)),
    "F7": ("AND", (1, 2, 3), (1, 2, 3, 4, 5)),
    "F8": ("AND", (4, 5), (1, 2, 3, 4, 5)),
    "F3-OR": ("OR", (1, 2, 3, 4, 5), (1, 2, 3, 4, 5)),
}
QUICK = ("F1", "F4")


def rules_for(op, read, answered):
    def platform(s):
        vals = [s[i] for i in read]
        out = vals[0]
        for v in vals[1:]:
            out = (out & v) if op == "AND" else (out | v)
        return out
    return [platform] + [(lambda s: s[0]) if i in answered else (lambda s, i=i: s[i]) for i in range(1, 6)]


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


def loop_label(loop):
    return "P" + "".join(f"A{i}" for i in sorted(loop))


def show(x):
    ties = ",".join(x["pooled_ties"]) if len(x["pooled_ties"]) <= 8 else f"{len(x['pooled_ties'])} subsets"
    print(f"{x['form']:<6} states={x['n_states']:<2} whole={x['whole_phi']:.6f} top={x['top']:.6f} "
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
    print(f"C2 four-party AND hub whole Φ={hub['whole_phi']:.6f}: PASS")
    names = QUICK if args.quick else list(FORMS)
    rows = []
    for f in names:
        op, read, ans = FORMS[f]
        rows.append(dict(form=f, op=op, read=list(read), answered=list(ans), loop=sorted(set(read) & set(ans)),
                         **analyse(rules_for(op, read, ans), LABELS)))
        show(rows[-1])
    if args.quick:
        return
    g = {x["form"]: x for x in rows}
    loop_of = lambda x: loop_label(x["loop"])
    scores = {
        "H1": all((g[f]["whole_phi"] > 1e-6) == (f in ("F3", "F3-OR")) for f in g)
        and all(abs(g[f]["whole_phi"] - 5.0) < 1e-6 for f in ("F3", "F3-OR")),
        "H2": all(abs(g[f]["top"] - len(g[f]["loop"])) < 1e-6 and g[f]["pooled_ties"] == [loop_of(g[f])]
                  for f in ("F2", "F5", "F6", "F7")),
        "H3": all(abs(g[f]["top"] - 2.0) < 1e-6 and all(
            t.startswith("P") and set(t[1:].split("A")[1:]) <= {str(i) for i in g[f]["loop"]} and len(t) > 1
            for t in g[f]["pooled_ties"]) for f in ("F1", "F8")) and g["F1"]["pooled_ties"] == ["PA3"],
        "H4": abs(g["F4"]["top"] - 1.0) < 1e-6 and not any(t.startswith("P") for t in g["F4"]["pooled_ties"]),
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
