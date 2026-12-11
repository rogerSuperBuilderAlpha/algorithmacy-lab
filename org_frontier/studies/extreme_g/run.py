"""Extreme votes: where the extra factor g leaves 1, what it depends on, and whether it depends on n.

Run from the repo root:
  python org_frontier/studies/extreme_g/run.py --quick   # CI subset, ~5 s
  python org_frontier/studies/extreme_g/run.py --write   # full run
Hypotheses are fixed in hypotheses.md before this script existed (exploration values in results/explore.json).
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

HERE = Path(__file__).parent
HYPOTHESES_COMMIT = "308561fec07fde811a47bee168e1d958793e6063"
RULES = {"OR3": ((1, 1, 1), 1), "AND3": ((1, 1, 1), 3), "OR4": ((1,) * 4, 1), "AND4": ((1,) * 4, 4),
         "OR5": ((1,) * 5, 1), "AND5": ((1,) * 5, 5)}
H1_GRID = {0.1: (0.0, 0.05, 0.1, 0.12, 0.14, 0.15, 0.2, 0.22, 0.3, 0.38, 0.4, 0.46),
           0.3: (0.0, 0.1, 0.2, 0.3, 0.32, 0.35, 0.36, 0.4, 0.44, 0.45, 0.48)}
H2_X = (0.9, 0.7, 0.5, 0.3, 0.1)
H2_ETAS = (0.1, 0.2, 0.3)
H3_EPS = (0.24, 0.3, 0.4, 0.46)
OR3_G = {0.24: 0.8908661737998336, 0.3: 0.7158928478088233, 0.4: 0.3879152105411294, 0.46: 0.16374563162338923}


def h2_eps(x, eta):
    return round(0.5 - x * (0.5 - eta), 10)


def build_cases():
    cases = set()
    for eta, grid in H1_GRID.items():
        cases |= {("OR3", eta, e) for e in grid}
    for eta in H2_ETAS:
        cases |= {("OR3", eta, h2_eps(x, eta)) for x in H2_X} | {("OR3", eta, 0.0)}
    for rule in ("OR4", "AND4", "OR5", "AND5"):
        cases |= {(rule, 0.2, e) for e in (0.0, 0.1, 0.2) + H3_EPS}
    return sorted(cases, key=lambda c: (-len(RULES[c[0]][0]), c))


def whole(case):
    name, eta, eps = case
    w, q = RULES[name]
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best = 0.0
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        best = max(best, float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi))
    return dict(form=name, n=n, eta=eta, eps=eps, whole_phi=best)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    cases = [("OR3", 0.2, 0.0), ("OR3", 0.2, 0.3)] if args.quick else build_cases()
    with Pool(min(len(cases), os.cpu_count() or 1)) as pool:
        rows = pool.map(whole, cases, chunksize=1)
    if args.quick:
        for x in rows:
            print(f"{x['form']} eta={x['eta']} eps={x['eps']} whole={x['whole_phi']:.6f}")
        return
    by = {(r["form"], r["eta"], r["eps"]): r for r in rows}
    for r in rows:
        phi0 = by[(r["form"], r["eta"], 0.0)]["whole_phi"]
        r["ratio"] = r["whole_phi"] / phi0
        r["g"] = r["ratio"] / (1 - r["eps"]) ** r["n"]
    g = lambda name, eta, eps: by[(name, eta, eps)]["g"]  # noqa: E731
    h1_rows = [dict(eta=eta, eps=e, g=g("OR3", eta, e),
                    ok=(abs(g("OR3", eta, e) - 1) <= 1e-9) if e <= eta + 1e-12 else (g("OR3", eta, e) < 1 - 1e-6))
               for eta, grid in H1_GRID.items() for e in grid]
    h2_rows = []
    for x in H2_X:
        gs = {eta: g("OR3", eta, h2_eps(x, eta)) for eta in H2_ETAS}
        spread = max(gs.values()) - min(gs.values())
        h2_rows.append(dict(x=x, g_by_eta={str(k): v for k, v in gs.items()}, spread=spread, ok=spread <= 1e-6))
    h3_rows = [dict(form=r, eps=e, g=g(r, 0.2, e), or3_g=OR3_G[e],
                    rel_err=abs(g(r, 0.2, e) - OR3_G[e]) / OR3_G[e],
                    ok=abs(g(r, 0.2, e) - OR3_G[e]) <= 1e-9 * OR3_G[e])
               for r in ("OR4", "AND4", "OR5", "AND5") for e in H3_EPS]
    h4_rows = [dict(form=r, eps=e, ratio=by[(r, 0.2, e)]["ratio"], expected=(1 - e) ** by[(r, 0.2, e)]["n"],
                    ok=abs(by[(r, 0.2, e)]["ratio"] - (1 - e) ** by[(r, 0.2, e)]["n"]) <= 1e-9)
               for r in ("OR4", "AND4", "OR5", "AND5") for e in (0.1, 0.2)]
    scores = {"H1": all(r["ok"] for r in h1_rows), "H2": all(r["ok"] for r in h2_rows),
              "H3": all(r["ok"] for r in h3_rows), "H4": all(r["ok"] for r in h4_rows)}
    scores = {k: "SUPPORTED" if v else "REFUTED" for k, v in scores.items()}
    print("H1 misses:", [(r["eta"], r["eps"], round(r["g"], 9)) for r in h1_rows if not r["ok"]])
    for r in h2_rows:
        print(f"H2 x={r['x']}: " + ", ".join(f"eta={k}: {v:.6f}" for k, v in r["g_by_eta"].items()) + f" spread={r['spread']:.2e}")
    for r in h3_rows:
        print(f"H3 {r['form']} eps={r['eps']}: g={r['g']:.9f} OR3 g={r['or3_g']:.9f} rel_err={r['rel_err']:.2e}")
    for r in h4_rows:
        print(f"H4 {r['form']} eps={r['eps']}: ratio={r['ratio']:.9f} (1-e)^n={r['expected']:.9f}")
    print(scores)
    if args.write:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, scores=scores,
            h1_rows=h1_rows, h2_rows=h2_rows, h3_rows=h3_rows, h4_rows=h4_rows, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
