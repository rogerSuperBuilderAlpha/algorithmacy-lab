"""Swapping reading noise and party-side flips (see hypotheses.md, fixed before this script existed).

Run from the repo root:
  python org_frontier/studies/noise_swap/run.py --quick   # CI subset, ~5 s
  python org_frontier/studies/noise_swap/run.py --write   # full run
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
HYPOTHESES_COMMIT = "1de844b3f7483edc668fbe1dd3c8b8fa4ba510c5"
REL = 1e-9
RULES = {"OR3": ((1, 1, 1), 1), "AND3": ((1, 1, 1), 3), "OR4": ((1,) * 4, 1), "AND4": ((1,) * 4, 4),
         "OR5": ((1,) * 5, 1), "MAJ3": ((1, 1, 1), 2), "112q2": ((1, 1, 2), 2)}
X3 = (0.05, 0.15, 0.25, 0.35, 0.45)
P3 = ((0.05, 0.15), (0.15, 0.05), (0.05, 0.35), (0.35, 0.05), (0.15, 0.25), (0.25, 0.15), (0.15, 0.45), (0.45, 0.15),
      (0.25, 0.35), (0.35, 0.25))
X4 = (0.05, 0.15, 0.25, 0.35)
P4 = ((0.05, 0.35), (0.35, 0.05), (0.15, 0.25), (0.25, 0.15))
GROUPS = {"OR3": (P3, X3), "AND3": (P3, X3), "OR4": (P4, X4), "AND4": (P4, X4), "OR5": (P4, X4),
          "MAJ3": (P4, ()), "112q2": (P4, ())}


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


def build_cases():
    cases = set()
    for name, (pairs, xs) in GROUPS.items():
        cases |= {(name, e, p) for e, p in pairs} | {(name, x, 0.0) for x in xs}
    return sorted(cases, key=lambda c: (-len(RULES[c[0]][0]), c))


def close(a, b):
    return abs(a - b) <= REL * max(abs(b), 1e-12)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    cases = [("OR3", 0.15, 0.05), ("OR3", 0.05, 0.15)] if args.quick else build_cases()
    with Pool(min(len(cases), os.cpu_count() or 1)) as pool:
        rows = pool.map(whole, cases, chunksize=1)
    if args.quick:
        for x in sorted(rows, key=lambda r: r["eta"]):
            print(f"{x['form']} eta={x['eta']} eps={x['eps']} whole={x['whole_phi']:.6f}")
        return
    W = {(r["form"], r["eta"], r["eps"]): r["whole_phi"] for r in rows}
    law_rows, sym_rows = [], []
    for name, (pairs, xs) in GROUPS.items():
        n = len(RULES[name][0])
        for eta, eps in pairs:
            if name in ("MAJ3", "112q2"):
                continue
            pred = (1 - min(eta, eps)) ** n * W[(name, max(eta, eps), 0.0)]
            law_rows.append(dict(form=name, n=n, eta=eta, eps=eps, whole=W[(name, eta, eps)], predicted=pred,
                                 ok=close(W[(name, eta, eps)], pred)))
    for name, (pairs, xs) in GROUPS.items():
        for eta, eps in pairs:
            if eta < eps:
                a, b = W[(name, eta, eps)], W[(name, eps, eta)]
                sym_rows.append(dict(form=name, eta=eta, eps=eps, whole=a, swapped=b, ok=close(a, b)))
    g_pred = W[("OR3", 0.35, 0.0)] / W[("OR3", 0.05, 0.0)] * (0.95 / 0.65) ** 3
    g_meas = (W[("OR3", 0.05, 0.35)] / W[("OR3", 0.05, 0.0)]) / (0.65 ** 3)
    h1 = [r for r in law_rows if r["form"] in ("OR3", "AND3")]
    h2 = [r for r in law_rows if r["form"] in ("OR4", "AND4", "OR5")]
    h3 = [r for r in sym_rows if r["form"] in ("OR3", "AND3", "OR4", "AND4", "OR5")]
    h4 = [r for r in sym_rows if r["form"] in ("MAJ3", "112q2")]
    scores = {"H1": all(r["ok"] for r in h1), "H2": all(r["ok"] for r in h2), "H3": all(r["ok"] for r in h3),
              "H4": any(not r["ok"] for r in h4), "H5": close(g_meas, g_pred)}
    for r in law_rows:
        print(f"law {r['form']:<5} eta={r['eta']:<4} eps={r['eps']:<4} whole={r['whole']:.9f} predicted={r['predicted']:.9f} {'ok' if r['ok'] else 'MISS'}")
    for r in sym_rows:
        print(f"sym {r['form']:<5} ({r['eta']}, {r['eps']}) {r['whole']:.9f} vs swapped {r['swapped']:.9f} {'ok' if r['ok'] else 'DIFFERENT'}")
    print(f"H5 g measured {g_meas:.9f} predicted {g_pred:.9f}")
    print(f"counts: H1 {sum(r['ok'] for r in h1)}/{len(h1)} H2 {sum(r['ok'] for r in h2)}/{len(h2)} "
          f"H3 {sum(r['ok'] for r in h3)}/{len(h3)} H4 symmetric {sum(r['ok'] for r in h4)}/{len(h4)}")
    print({k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()})
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, rel_tol=REL, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()},
            g_measured=g_meas, g_predicted=g_pred, law_rows=law_rows, sym_rows=sym_rows, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
