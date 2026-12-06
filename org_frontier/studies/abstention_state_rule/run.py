"""Second prospective test of the abstention state rule (see hypotheses.md, fixed before this script existed).

Run from the repo root:
  python org_frontier/studies/abstention_state_rule/run.py --quick   # CI subset, ~10 s
  python org_frontier/studies/abstention_state_rule/run.py --write   # all 14 rules, a = 0 ... 0.5
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from itertools import combinations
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
HYPOTHESES_COMMIT = "07332c0518fd39ff6de0d6956de33978b5a4f09f"
ETA = 0.2
TOL = 1e-9
RULES = {
    "113q1": ((1, 1, 3), 1), "113q3": ((1, 1, 3), 3), "113q4": ((1, 1, 3), 4),
    "122q3": ((1, 2, 2), 3), "122q4": ((1, 2, 2), 4),
    "1123q4": ((1, 1, 2, 3), 4), "1123q5": ((1, 1, 2, 3), 5), "1133q4": ((1, 1, 3, 3), 4),
    "1222q3": ((1, 2, 2, 2), 3), "1122q2": ((1, 1, 2, 2), 2), "1122q4": ((1, 1, 2, 2), 4),
    "1of5": ((1, 1, 1, 1, 1), 1), "2of5": ((1, 1, 1, 1, 1), 2), "4of5": ((1, 1, 1, 1, 1), 4),
}
GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5)


def law(w, q):
    total, n = sum(w), len(w)
    return sum(1 for k in range(n + 1) for g in combinations(range(n), k)
               if not (sum(w[i] for i in g) >= q or sum(w[i] for i in g) >= total - q + 1))


def abstain_tpm(w, q, a):
    tpm = input_tpm(table_of(w, q), len(w), ETA)
    tpm[:, 1:] = tpm[:, 1:] * (1 - a)
    return tpm


def sweep(case):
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


def f_of(row):
    st = [0] + [1] * row["n"]
    for s in row["states"]:
        if s["state"] == st:
            return s["phi"]
    return None


def kind(row, f0):
    if row["whole_phi"] <= TOL:
        return "zero"
    if f0 is not None and row["whole_phi"] - f0 <= TOL:
        return "tie"
    ks = {"yes" if s[0] == 1 and all(s[1:]) else ("no" if not any(s[1:]) else "other") for s in row["argmax_states"]}
    return ks.pop() if len(ks) == 1 else "other"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for a in (0.0, 0.3):
            x = sweep(("113q1", a))
            print(f"113q1 a={a} whole={x['whole_phi']:.6f} f={f_of(x):.6f}")
        return
    cases = sorted(((n, a) for n in RULES for a in GRID), key=lambda c: -len(RULES[c[0]][0]))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    by = {(r["form"], r["a"]): r for r in rows}
    rules, pts = {}, []
    for name, (w, q) in RULES.items():
        n, R = len(w), law(w, q)
        r0 = by[(name, 0.0)]
        f0 = f_of(r0)
        cls = kind(r0, f0)
        rules[name] = dict(weights=list(w), q=q, n=n, R=R, phi0=r0["whole_phi"], f0=f0, cls=cls,
                           argmax0=r0["argmax_states"])
        for a in GRID[1:]:
            r = by[(name, a)]
            fa = f_of(r)
            pts.append(dict(form=name, n=n, a=a, cls=cls, R=R, phi0=r0["whole_phi"], whole_phi=r["whole_phi"],
                            ratio=None if cls == "zero" else r["whole_phi"] / r0["whole_phi"], f0=f0, fa=fa,
                            argmax_states=r["argmax_states"]))
    live = [p for p in pts if p["cls"] != "zero"]
    h1 = [p for p in live if p["fa"] is not None and p["f0"] is not None]
    H = {}
    H["H1"] = (sum(abs(p["fa"] - p["f0"]) <= TOL for p in h1), len(h1))
    h2 = [p for p in live if p["f0"] is not None]
    H["H2"] = (sum(p["whole_phi"] >= p["f0"] - TOL for p in h2), len(h2))
    h3 = [p for p in live if p["cls"] == "tie"]
    H["H3"] = (sum(abs(p["ratio"] - 1) <= TOL for p in h3), len(h3))
    h4 = [p for p in live if p["cls"] == "yes" and p["a"] <= 0.4]
    H["H4"] = (sum(min(abs(p["ratio"] - 1), abs(p["ratio"] - p["R"] * (1 - p["a"]) ** p["n"])) <= TOL for p in h4), len(h4))
    h5 = [p for p in live if p["cls"] == "yes" and p["a"] == 0.5]
    H["H5"] = (sum(abs(p["whole_phi"] - p["f0"]) <= TOL for p in h5), len(h5))
    h6 = [p for p in live if p["cls"] == "no" and p["a"] <= 0.2]
    H["H6"] = (sum(abs(p["ratio"] - 1 / (1 + p["a"] ** p["n"])) <= TOL for p in h6), len(h6))
    H["H7"] = (sum(p["ratio"] > 1 + TOL for p in live), len(live))
    for name, v in rules.items():
        print(f"{name:<7} class={v['cls']:<5} R={v['R']:<3} phi0={v['phi0']:.6f} f0={'-' if v['f0'] is None else format(v['f0'], '.6f')} argmax0={v['argmax0']}")
    for p in sorted(live, key=lambda p: (p["form"], p["a"])):
        print(f"{p['form']:<7} {p['cls']:<5} a={p['a']:<4} whole={p['whole_phi']:.6f} ratio={p['ratio']:.6f} R(1-a)^n={p['R'] * (1 - p['a']) ** p['n']:.6f} "
              f"1/(1+a^n)={1 / (1 + p['a'] ** p['n']):.6f} f0={'-' if p['f0'] is None else format(p['f0'], '.6f')} fa={'-' if p['fa'] is None else format(p['fa'], '.6f')}")
    for k, (hit, tot) in H.items():
        print(f"{k}: {hit} of {tot}")
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA,
            rules=rules, counts={k: dict(hit=h, of=t) for k, (h, t) in H.items()}, points=pts,
            detail=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
