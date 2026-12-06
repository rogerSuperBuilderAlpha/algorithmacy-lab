"""The floor state and the abstention ratio, prospective test on 14 new rules (see hypotheses.md, fixed before this script).

Run from the repo root:
  python org_frontier/studies/abstention_floor_rule/run.py --quick               # CI: duplicate check + one rule, ~10 s
  python org_frontier/studies/abstention_floor_rule/run.py --phase A --write     # a = 0: strongest states and class
  python org_frontier/studies/abstention_floor_rule/run.py --phase B --write     # a = 0.1 ... 0.5 and scores
"""
import argparse
import itertools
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
HYPOTHESES_COMMIT = "864935c49f99047a1e21cd9258bb84cfe610930d"
ETA = 0.2
TOL = 1e-9
RULES = {
    "1112q4": ((1, 1, 1, 2), 4), "1113q4": ((1, 1, 1, 3), 4), "1122q5": ((1, 1, 2, 2), 5), "1123q3": ((1, 1, 2, 3), 3),
    "1223q4": ((1, 2, 2, 3), 4), "1223q5": ((1, 2, 2, 3), 5),
    "5of5": ((1,) * 5, 5), "11112q3": ((1, 1, 1, 1, 2), 3), "11112q5": ((1, 1, 1, 1, 2), 5),
    "11122q3": ((1, 1, 1, 2, 2), 3), "11122q5": ((1, 1, 1, 2, 2), 5), "11122q6": ((1, 1, 1, 2, 2), 6),
    "11222q4": ((1, 1, 2, 2, 2), 4), "11222q7": ((1, 1, 2, 2, 2), 7),
}
# rules of the three earlier abstention studies (abstention_factor, abstention_prospective, abstention_state_rule)
PRIOR = {
    "MAJ3": ((1, 1, 1), 2), "1112q3": ((1, 1, 1, 2), 3), "1113q3": ((1, 1, 1, 3), 3), "2of4": ((1, 1, 1, 1), 2),
    "1122q3": ((1, 1, 2, 2), 3), "1112q2": ((1, 1, 1, 2), 2),
    "OR3": ((1, 1, 1), 1), "AND3": ((1, 1, 1), 3), "112q2": ((1, 1, 2), 2), "112q3": ((1, 1, 2), 3),
    "1of4": ((1, 1, 1, 1), 1), "3of4": ((1, 1, 1, 1), 3), "4of4": ((1, 1, 1, 1), 4), "1222q4": ((1, 2, 2, 2), 4),
    "3of5": ((1,) * 5, 3),
    "113q1": ((1, 1, 3), 1), "113q3": ((1, 1, 3), 3), "113q4": ((1, 1, 3), 4), "122q3": ((1, 2, 2), 3),
    "122q4": ((1, 2, 2), 4), "1123q4": ((1, 1, 2, 3), 4), "1123q5": ((1, 1, 2, 3), 5), "1133q4": ((1, 1, 3, 3), 4),
    "1222q3": ((1, 2, 2, 2), 3), "1122q2": ((1, 1, 2, 2), 2), "1122q4": ((1, 1, 2, 2), 4), "1of5": ((1,) * 5, 1),
    "2of5": ((1,) * 5, 2), "4of5": ((1,) * 5, 4),
}
GRID_B = (0.1, 0.2, 0.3, 0.4, 0.5)


def truth(w, q):
    n = len(w)
    return tuple(int(sum(w[i] for i in range(n) if (m >> i) & 1) >= q) for m in range(2 ** n))


def canon(w, q):
    n, t = len(w), truth(w, q)
    return min(tuple(t[sum(((m >> p[i]) & 1) << i for i in range(n))] for m in range(2 ** n))
               for p in itertools.permutations(range(n)))


def no_dummy(w, q):
    n, t = len(w), truth(w, q)
    return all(any(t[m] != t[m ^ (1 << i)] for m in range(2 ** n)) for i in range(n))


def dedupe_report():
    prior = {canon(*v) for v in PRIOR.values()}
    mine = {}
    dup_prior = [k for k, v in RULES.items() if canon(*v) in prior]
    dup_self = []
    for k, v in RULES.items():
        c = canon(*v)
        if c in mine:
            dup_self.append((k, mine[c]))
        mine[c] = k
    dummies = [k for k, v in RULES.items() if not no_dummy(*v)]
    return dict(n_new=len(RULES), n_prior=len(PRIOR), duplicates_of_prior=dup_prior, duplicates_among_new=dup_self,
                with_dummy_party=dummies)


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


def classify(argmax, n):
    floor = [0] + [1] * n
    top = [1] * (n + 1)
    if argmax == [floor]:
        return "floor-only"
    if floor in argmax:
        return "floor-tie"
    if argmax == [top]:
        return "yes-S1"
    if all(not any(s[1:]) for s in argmax):
        return "all-no"
    return "other"


def phase_a(write):
    cases = sorted(((k, 0.0) for k in RULES), key=lambda c: -len(RULES[c[0]][0]))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    classes = {}
    for x in sorted(rows, key=lambda r: list(RULES).index(r["form"])):
        x["class"] = classify(x["argmax_states"], x["n"])
        classes[x["form"]] = x["class"]
        print(f"{x['form']:<8} whole={x['whole_phi']:.6f} class={x['class']} argmax={x['argmax_states']}")
    scorable = sum(1 for v in classes.values() if v in ("floor-only", "yes-S1", "all-no"))
    print(f"H6: {scorable} of {len(RULES)} rules in floor-only / yes-S1 / all-no (need 8): {'SUPPORTED' if scorable >= 8 else 'REFUTED'}")
    if write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "phase_a.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA, classes=classes,
            h6_scorable=scorable, dedupe=dedupe_report(), detail=rows), indent=1) + "\n")


def phase_b(write):
    pa = json.load(open(HERE / "results" / "phase_a.json"))
    classes = pa["classes"]
    phi0 = {r["form"]: r["whole_phi"] for r in pa["detail"]}
    states0 = {r["form"]: {tuple(s["state"]): s["phi"] for s in r["states"]} for r in pa["detail"]}
    cases = sorted(((k, a) for k in RULES for a in GRID_B), key=lambda c: -len(RULES[c[0]][0]))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    detail = []
    for x in rows:
        name, a, n = x["form"], x["a"], x["n"]
        floor = tuple([0] + [1] * n)
        sa = {tuple(s["state"]): s["phi"] for s in x["states"]}
        ratio = x["whole_phi"] / phi0[name] if phi0[name] > TOL else None
        fl = None if (floor not in sa or floor not in states0[name]) else dict(
            phi_a=sa[floor], phi_0=states0[name][floor], same=abs(sa[floor] - states0[name][floor]) <= TOL)
        detail.append(dict(form=name, n=n, a=a, cls=classes[name], phi0=phi0[name], whole_phi=x["whole_phi"], ratio=ratio,
                           floor=fl, argmax_states=x["argmax_states"], n_states=x["n_states"], states=x["states"]))
    D = {(r["form"], r["a"]): r for r in detail}

    def hit(r, pred):
        return r["ratio"] is not None and abs(r["ratio"] - pred) <= TOL

    h1 = [r for r in detail if r["floor"] is not None]
    h2 = [r for r in detail if r["cls"] in ("floor-only", "floor-tie") and r["ratio"] is not None]
    h3 = [r for r in detail if r["cls"] == "floor-only" and r["a"] <= 0.4]
    h4 = [r for r in detail if r["cls"] == "yes-S1" and r["a"] <= 0.4]
    h5a = [r for r in detail if r["cls"] == "all-no" and r["a"] <= 0.2]
    h5b = [r for r in detail if r["cls"] == "all-no" and 0.3 <= r["a"] <= 0.4]
    res = {
        "H1": (all(r["floor"]["same"] for r in h1), f"{sum(r['floor']['same'] for r in h1)}/{len(h1)}"),
        "H2": (all(r["ratio"] >= 1 - TOL for r in h2), f"{sum(r['ratio'] >= 1 - TOL for r in h2)}/{len(h2)}"),
        "H3": (all(hit(r, 1.0) for r in h3), f"{sum(hit(r, 1.0) for r in h3)}/{len(h3)}"),
        "H4": (all(hit(r, (1 - r['a']) ** r['n']) for r in h4), f"{sum(hit(r, (1 - r['a']) ** r['n']) for r in h4)}/{len(h4)}"),
        "H5": (bool(h5a) and all(hit(r, 1 / (1 + r['a'] ** r['n'])) for r in h5a) and
               all(r['ratio'] <= 1 / (1 + r['a'] ** r['n']) - TOL for r in h5b),
               f"hits {sum(hit(r, 1 / (1 + r['a'] ** r['n'])) for r in h5a)}/{len(h5a)}, below {sum(r['ratio'] <= 1 / (1 + r['a'] ** r['n']) - TOL for r in h5b)}/{len(h5b)}"),
        "H6": (pa["h6_scorable"] >= 8, f"{pa['h6_scorable']}/{len(RULES)}"),
    }
    for r in sorted(detail, key=lambda r: (list(RULES).index(r["form"]), r["a"])):
        fl = r["floor"]
        print(f"{r['form']:<8} {r['cls']:<10} a={r['a']:<4} whole={r['whole_phi']:.6f} ratio={'-' if r['ratio'] is None else format(r['ratio'], '.6f')} "
              f"floor_same={'-' if fl is None else fl['same']}")
    for k, (ok, c) in res.items():
        print(k, "SUPPORTED" if ok else "REFUTED", c)
    if write:
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA, classes=classes,
            scores={k: ("SUPPORTED" if ok else "REFUTED") for k, (ok, _) in res.items()},
            counts={k: c for k, (_, c) in res.items()}, detail=detail), indent=1) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--phase", choices=("A", "B"))
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if args.quick:
        d = dedupe_report()
        print(f"new rules {d['n_new']} against {d['n_prior']} earlier: duplicates of earlier {len(d['duplicates_of_prior'])}, "
              f"duplicates among new {len(d['duplicates_among_new'])}, with a dummy party {len(d['with_dummy_party'])}")
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        x = sweep(("1112q4", 0.0))
        print(f"1112q4 a=0 whole={x['whole_phi']:.6f} class={classify(x['argmax_states'], x['n'])}")
        return
    (phase_a if args.phase == "A" else phase_b)(args.write)


if __name__ == "__main__":
    main()
