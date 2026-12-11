"""Where does the party-noise factor stop holding? ε-grid crossover test.

Run from the repo root: python org_frontier/studies/factor_crossover/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md before this script existed.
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
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

REL_TOL = 1e-10
HYPOTHESES_COMMIT = "f14df0590aaeafa3c2b62b6e69ea9251f02feb52"

GRID4 = (0.0, 0.1, 0.2, 0.3, 0.34, 0.36, 0.38, 0.4, 0.44, 0.48, 0.5)
GRID5 = (0.0, 0.3, 0.35, 0.4, 0.45, 0.5)
RULES = {  # name: (weights, quota)
    "MAJ3": ((1, 1, 1), 2),
    "2of4": ((1, 1, 1, 1), 2),
    "1112q3": ((1, 1, 1, 2), 3),
    "1122q3": ((1, 1, 2, 2), 3),
    "1113q3": ((1, 1, 1, 3), 3),
    "1112q2": ((1, 1, 1, 2), 2),
    "3of5": ((1, 1, 1, 1, 1), 3),
    "2of5": ((1, 1, 1, 1, 1), 2),
}
CASES = []
for name in ("MAJ3", "2of4", "1112q3", "1122q3", "1113q3", "1112q2"):
    for e in GRID4:
        CASES.append((name, 0.2, e))
for e in GRID4:
    CASES.append(("2of4", 0.05, e))
for name in ("3of5", "2of5"):
    for e in GRID5:
        CASES.append((name, 0.2, e))
QUICK = [("2of4", 0.2, 0.36), ("MAJ3", 0.2, 0.4)]


def factor(n, eps):
    r = eps / (1 - eps)
    return 1.0 / (1.0 + r ** n)


def whole(case):
    name, eta, eps = case
    w, q = RULES[name]
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best, best_state, count = 0.0, None, 0
    for index in reachable_states(tpm, n + 1):
        state = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, state, tuple(range(n + 1)))).phi)
        count += 1
        if v > best:
            best, best_state = v, list(state)
    return dict(form=name, weights=list(w), q=q, n=n, eta=eta, eps=eps, n_states=count,
                whole_phi=best, argmax_state=best_state)


def show(x):
    print(f"{x['form']:<7} eta={x['eta']:<4} eps={x['eps']:<4} states={x['n_states']} whole={x['whole_phi']:.6f}")


def A(eps):
    return 5 * (1 - eps) ** 4


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    cases = QUICK if args.quick else CASES
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(whole, cases, chunksize=1)
    if args.quick:
        for x in rows:
            show(x)
        return
    by = {(x["form"], x["eta"], x["eps"]): x for x in rows}
    detail = []
    for (name, eta, eps), x in by.items():
        phi0 = by[(name, eta, 0.0)]["whole_phi"]
        ratio = x["whole_phi"] / phi0 if phi0 > 1e-9 else None
        pred = phi0 * factor(x["n"], eps)
        rel = abs(x["whole_phi"] - pred) / phi0 if phi0 > 1e-9 else None
        matched = (rel is not None and rel <= REL_TOL)
        detail.append(dict(form=name, eta=eta, eps=eps, n=x["n"], phi0=phi0, whole_phi=x["whole_phi"],
                           ratio=ratio, factor=factor(x["n"], eps), rel_err=rel, matched=matched,
                           n_states=x["n_states"], argmax_state=x["argmax_state"]))
    d = {(r["form"], r["eta"], r["eps"]): r for r in detail}
    series = lambda name, eta: sorted(r["eps"] for r in detail if r["form"] == name and r["eta"] == eta)  # noqa: E731

    # H1
    h1 = all(d[k]["whole_phi"] <= 1e-9 and not d[k]["matched"] for k in d if k[2] == 0.5)
    # H2: matches form a prefix of the grid for eps in (0, 0.48]
    h2_detail = {}
    for name, eta in sorted({(r["form"], r["eta"]) for r in detail}):
        flags = [d[(name, eta, e)]["matched"] for e in series(name, eta) if 0 < e <= 0.48]
        first_miss = flags.index(False) if False in flags else len(flags)
        h2_detail[f"{name}@{eta}"] = dict(flags=flags, prefix=not any(flags[first_miss:]))
    h2 = all(v["prefix"] for v in h2_detail.values())
    # H3
    h3_rows = []
    h3 = True
    for eta in (0.2, 0.05):
        for e in (0.1, 0.2, 0.3, 0.34):
            ok = d[("2of4", eta, e)]["matched"]
            h3_rows.append(dict(eta=eta, eps=e, claim="match", got="match" if ok else "miss"))
            h3 = h3 and ok
        for e in (0.36, 0.38, 0.4, 0.44, 0.48):
            r = d[("2of4", eta, e)]
            ok = (not r["matched"]) and abs(r["ratio"] - A(e)) <= 1e-9 * A(e)
            h3_rows.append(dict(eta=eta, eps=e, claim="miss, ratio=5(1-e)^4", predicted=A(e),
                                measured=r["ratio"], got="ok" if ok else "fail"))
            h3 = h3 and ok
    # H4
    h4_rows = {}
    for name, top in (("MAJ3", 0.48), ("1112q3", 0.48), ("1113q3", 0.48), ("3of5", 0.45)):
        flags = {e: d[(name, 0.2, e)]["matched"] for e in series(name, 0.2) if 0 < e <= top}
        h4_rows[name] = flags
    h4 = all(all(f.values()) for f in h4_rows.values())
    # H5
    h5 = d[("2of5", 0.2, 0.3)]["matched"] and (not d[("2of5", 0.2, 0.4)]["matched"]) \
        and d[("2of5", 0.2, 0.4)]["ratio"] > 1 and d[("2of5", 0.2, 0.45)]["ratio"] > 1
    # H6
    r6 = d[("1122q3", 0.2, 0.4)]
    h6 = d[("1122q3", 0.2, 0.3)]["matched"] and (not r6["matched"]) and abs(r6["ratio"] - 0.648) > 1e-6
    scores = {k: ("SUPPORTED" if v else "REFUTED") for k, v in
              dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6).items()}
    for r in sorted(detail, key=lambda r: (r["form"], r["eta"], r["eps"])):
        rel = "-" if r["rel_err"] is None else f"{r['rel_err']:.3e}"
        ratio = "-" if r["ratio"] is None else f"{r['ratio']:.6f}"
        print(f"{r['form']:<7} eta={r['eta']:<4} eps={r['eps']:<4} whole={r['whole_phi']:.6f} ratio={ratio} "
              f"factor={r['factor']:.6f} rel={rel} {'match' if r['matched'] else 'miss'}")
    for k, v in scores.items():
        print(f"{k}: {v}")
    if args.write:
        out = Path(__file__).parent / "results" / "results.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, rel_tol=REL_TOL, hypotheses_commit=HYPOTHESES_COMMIT,
            scores=scores, h2_flags=h2_detail, h3_rows=h3_rows,
            h4_flags={k: {str(e): v for e, v in f.items()} for k, f in h4_rows.items()},
            detail=detail), indent=1) + "\n")


if __name__ == "__main__":
    main()
