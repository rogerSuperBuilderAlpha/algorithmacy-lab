"""Prospective test of the abstention state rule (see hypotheses.md, fixed before this script existed).

Run from the repo root:
  python org_frontier/studies/abstention_prospective/run.py --quick         # CI subset, ~10 s
  python org_frontier/studies/abstention_prospective/run.py --phase A --write   # a = 0 maximizing states + class
  python org_frontier/studies/abstention_prospective/run.py --phase B --write   # a = 0.1 ... 0.5 and scores
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for, table_of  # noqa: E402

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "b50db6a6a200818500ab96d1fb3fc3a485cb3f3f"
ETA = 0.2
TOL = 1e-9
RULES = {
    "OR3": ((1, 1, 1), 1),
    "AND3": ((1, 1, 1), 3),
    "112q2": ((1, 1, 2), 2),
    "112q3": ((1, 1, 2), 3),
    "1of4": ((1, 1, 1, 1), 1),
    "3of4": ((1, 1, 1, 1), 3),
    "4of4": ((1, 1, 1, 1), 4),
    "1222q4": ((1, 2, 2, 2), 4),
    "3of5": ((1, 1, 1, 1, 1), 3),
}
GUESS = {"AND3": "all-yes", "112q3": "all-yes", "4of4": "all-yes", "1222q4": "all-yes", "OR3": "all-no",
         "1of4": "all-no", "112q2": "all-yes", "3of4": "all-yes", "3of5": "all-yes"}
GRID_B = (0.1, 0.2, 0.3, 0.4, 0.5)


def abstain_tpm(w, q, a):
    tpm = input_tpm(table_of(w, q), len(w), ETA)
    tpm[:, 1:] = tpm[:, 1:] * (1 - a)
    return tpm


def sweep(case):
    """All reachable states' whole raw phi for (rule, a)."""
    name, a = case
    w, q = RULES[name]
    n = len(w)
    tpm = abstain_tpm(w, q, a)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    states = []
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
        states.append((list(st), v))
    best = max(v for _, v in states)
    argmax = [s for s, v in states if v >= best - TOL]
    return dict(form=name, weights=list(w), q=q, n=n, eta=ETA, a=a, n_states=len(states), whole_phi=best,
                argmax_states=argmax, states=[dict(state=s, phi=v) for s, v in states])


def kind(argmax):
    ks = {"all-yes" if all(s[1:]) else ("all-no" if not any(s[1:]) else "mixed") for s in argmax}
    return ks.pop() if len(ks) == 1 and "mixed" not in ks else "unscored"


def predicted(cls, a, n):
    return 1.0 if cls == "all-yes" else (1 / (1 + a ** n) if cls == "all-no" else None)


def phase_a(write):
    cases = sorted(((n, 0.0) for n in RULES), key=lambda c: -len(RULES[c[0]][0]))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    classes = {}
    for x in rows:
        x["class"] = kind(x["argmax_states"])
        classes[x["form"]] = x["class"]
        print(f"{x['form']:<7} whole={x['whole_phi']:.6f} class={x['class']} argmax={x['argmax_states']}")
    right = sum(GUESS[k] == v for k, v in classes.items())
    print(f"H0: {right} of 9 classes guessed (need 7): {'SUPPORTED' if right >= 7 else 'REFUTED'}")
    print(f"H4: all-no rules = {[k for k, v in classes.items() if v == 'all-no']}")
    if write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "phase_a.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA, classes=classes,
            guess=GUESS, h0_right=right, detail=rows), indent=1) + "\n")


def phase_b(write):
    pa = json.load(open(HERE / "results" / "phase_a.json"))
    classes = pa["classes"]
    phi0 = {r["form"]: r["whole_phi"] for r in pa["detail"]}
    cases = sorted(((n, a) for n in RULES for a in GRID_B), key=lambda c: -len(RULES[c[0]][0]))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    detail = []
    for x in rows:
        name, a, n = x["form"], x["a"], x["n"]
        cls = classes[name]
        degenerate = phi0[name] <= TOL  # whole Phi is 0 at a = 0: the ratio is undefined
        ratio = None if degenerate else x["whole_phi"] / phi0[name]
        pred = None if degenerate else predicted(cls, a, n)
        detail.append(dict(form=name, n=n, a=a, cls=cls, phi0=phi0[name], whole_phi=x["whole_phi"], ratio=ratio,
                           predicted=pred, abs_err=None if pred is None else abs(ratio - pred),
                           hit=None if pred is None else abs(ratio - pred) <= TOL, degenerate=degenerate,
                           argmax_states=x["argmax_states"], n_states=x["n_states"], states=x["states"]))
    for r in sorted(detail, key=lambda r: (r["form"], r["a"])):
        p = "-" if r["predicted"] is None else f"{r['predicted']:.6f}"
        print(f"{r['form']:<7} {r['cls']:<8} a={r['a']:<4} whole={r['whole_phi']:.6f} ratio={'-' if r['ratio'] is None else format(r['ratio'], '.6f')} pred={p} "
              f"{'hit' if r['hit'] else ('MISS' if r['hit'] is False else 'unscored')}")
    core = [r for r in detail if r["a"] <= 0.4 and r["predicted"] is not None]
    h1 = [r for r in core if r["cls"] == "all-yes"]
    h2 = [r for r in core if r["cls"] == "all-no"]
    scores = {
        "H0": "SUPPORTED" if pa["h0_right"] >= 7 else "REFUTED",
        "H1": "SUPPORTED" if h1 and all(r["hit"] for r in h1) else ("REFUTED" if h1 else "UNTESTED"),
        "H2": "SUPPORTED" if h2 and all(r["hit"] for r in h2) else ("REFUTED" if h2 else "UNTESTED"),
        "H3": "SUPPORTED" if any(r["hit"] is False for r in detail if r["a"] == 0.5) else "REFUTED",
        "H4": "SUPPORTED" if any(v == "all-no" for v in classes.values()) else "REFUTED",
    }
    print(f"scored points a<=0.4: {len(core)}, hit {sum(r['hit'] for r in core)}")
    print(scores)
    if write:
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA,
            classes=classes, scores=scores, core_points=len(core), core_hits=sum(r["hit"] for r in core),
            detail=detail), indent=1) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--phase", choices=("A", "B"))
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        x = sweep(("OR3", 0.0))
        print(f"OR3 a=0 whole={x['whole_phi']:.6f} class={kind(x['argmax_states'])}")
        return
    (phase_a if args.phase == "A" else phase_b)(args.write)


if __name__ == "__main__":
    main()
