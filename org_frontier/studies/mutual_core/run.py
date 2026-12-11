"""Why does the mutual-read core score 6.0? Drop the exclusive parties one at a time.

Run from the repo root: python org_frontier/studies/mutual_core/run.py [--quick] [--write]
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

OPS = {"AND": lambda *v: int(all(v)), "OR": lambda *v: int(any(v))}
SHARED = {"AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "XOR": lambda a, b: a ^ b}
PAIRS = [("AND", "AND"), ("OR", "OR"), ("AND", "OR"), ("OR", "AND"), ("AND", "XOR"), ("OR", "XOR")]
QUICK = [("AND", "AND"), ("OR", "XOR")]
VARIANTS = {
    "full": ("P1", "P2", "A1", "A2", "A3"),
    "noA1": ("P1", "P2", "A2", "A3"),
    "noA3": ("P1", "P2", "A1", "A2"),
    "core": ("P1", "P2", "A2"),
}
PRIOR = ROOT / "org_frontier/studies/platforms_read_each_other/results/results.json"


def rules_for(op, sh, labels):
    """Mutual-read wiring: P1 reads its exclusive party (if present), A2 and P2; P2 likewise; A2 combines P1, P2."""
    ix = {n: i for i, n in enumerate(labels)}
    f = OPS[op]

    def platform(own, excl, other):
        reads = [ix[x] for x in (excl, "A2", other) if x in ix]
        return lambda s: f(*[s[i] for i in reads])

    rules = {"P1": platform("P1", "A1", "P2"), "P2": platform("P2", "A3", "P1"),
             "A1": lambda s: s[ix["P1"]], "A3": lambda s: s[ix["P2"]],
             "A2": lambda s: SHARED[sh](s[ix["P1"]], s[ix["P2"]])}
    return [rules[n] for n in labels]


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
    print(f"{x['op']:<3} {x['shared']:<3} {x['variant']:<4} states={x['n_states']:<2} "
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
    prior = {(r["op"], r["shared"]): r for r in json.loads(PRIOR.read_text())["rows"] if r["mutual"]}
    rows = []
    for op, sh in (QUICK if args.quick else PAIRS):
        for variant, labels in VARIANTS.items():
            rows.append(dict(op=op, shared=sh, variant=variant,
                             **analyse(rules_for(op, sh, labels), labels)))
    bad = [(x["op"], x["shared"]) for x in rows if x["variant"] == "full" and (
        abs(x["whole_phi"] - prior[(x["op"], x["shared"])]["whole_phi"]) > 1e-6
        or abs(x["top"] - prior[(x["op"], x["shared"])]["top"]) > 1e-6)]
    if bad:
        raise SystemExit(f"control failed: full variant differs from platforms_read_each_other for {bad}")
    print("C2 full variant reproduces platforms_read_each_other (whole Φ and top φ): PASS")
    for x in rows:
        show(x)
    if args.quick:
        return
    g = {(x["op"], x["shared"], x["variant"]): x for x in rows}
    scores = {
        "H1": abs(g[("AND", "AND", "core")]["whole_phi"] - 6.0) < 1e-6,
        "H2": abs(g[("OR", "OR", "core")]["whole_phi"] - g[("AND", "AND", "core")]["whole_phi"]) < 1e-6,
        "H3": abs(g[("AND", "AND", "noA1")]["top"] - 6.0) < 1e-6
              and "P1P2A2" in g[("AND", "AND", "noA1")]["pooled_ties"],
        "H4": all(abs(g[(o, s, "noA1")]["whole_phi"] - g[(o, s, "noA3")]["whole_phi"]) < 1e-6
                  and abs(g[(o, s, "noA1")]["top"] - g[(o, s, "noA3")]["top"]) < 1e-6 for o, s in PAIRS),
        "H5": g[("OR", "XOR", "core")]["whole_phi"] > 1e-6,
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
