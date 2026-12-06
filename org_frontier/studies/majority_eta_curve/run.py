"""Whole Phi of majority votes against reading noise eta (hypotheses.md committed before this ran).

Run from the repo root:
  python org_frontier/studies/majority_eta_curve/run.py --quick   # CI: MAJ3 eta 0.15/0.05 ratio, ~10 s
  python org_frontier/studies/majority_eta_curve/run.py --write   # all cases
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
HYPOTHESES_COMMIT = "f4868afa4bbecc236a46b3f7ef191d3c5283f4b9"
RULES = {"MAJ3": ((1, 1, 1), 2), "112q2": ((1, 1, 2), 2), "MAJ5": ((1,) * 5, 3)}
ETAS = (0.0, 0.02, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30)
CASES = ([("MAJ3", e, p) for e in ETAS for p in (0.31, 0.44)] + [("112q2", e, 0.31) for e in ETAS]
         + [("MAJ5", e, 0.31) for e in (0.0, 0.05, 0.15, 0.25)])


def whole_phi(case):
    name, eta, eps = case
    w, q = RULES[name]
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
    best = max(out, key=lambda s: out[s])
    return dict(form=name, n=n, eta=eta, eps=eps, whole_phi=out[best], strongest=best, states={k: v for k, v in sorted(out.items())})


def g(eta):
    return eta * (1 - eta) ** 3


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        a, b = whole_phi(("MAJ3", 0.15, 0.31)), whole_phi(("MAJ3", 0.05, 0.31))
        print(f"MAJ3 eps=0.31 whole(0.15)={a['whole_phi']:.6f} whole(0.05)={b['whole_phi']:.6f} ratio={a['whole_phi'] / b['whole_phi']:.5f}")
        return
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(whole_phi, sorted(CASES, key=lambda c: (-len(RULES[c[0]][0]), c)), chunksize=1)
    R = {(r["form"], r["eta"], r["eps"]): r["whole_phi"] for r in rows}
    pos = [e for e in ETAS if e > 0]
    scores = {}
    m31 = [R[("MAJ3", e, 0.31)] for e in ETAS]
    m44 = [R[("MAJ3", e, 0.44)] for e in ETAS]
    inc = lambda xs: all(b > a for a, b in zip(xs, xs[1:]))  # noqa: E731
    h1 = all(abs(R[("MAJ3", 0.0, p)]) < 1e-9 for p in (0.31, 0.44)) and all(
        inc([R[("MAJ3", e, p)] for e in (0.0, 0.02, 0.05, 0.10, 0.15)]) for p in (0.31, 0.44))
    scores["H1"] = (h1, f"zero at eta 0: {m31[0]:.2e}, {m44[0]:.2e}; increasing to 0.15: {inc(m31[:5])}, {inc(m44[:5])}")
    ratio31 = {e: R[("MAJ3", e, 0.31)] / g(e) for e in pos}
    dev = {e: abs(ratio31[e] / ratio31[0.15] - 1) for e in pos}
    spread = max(ratio31.values()) / min(ratio31.values()) - 1
    scores["H2"] = (max(dev.values()) <= 0.02 and max(dev.values()) > 1e-6, f"max deviation from eta 0.15 value {max(dev.values()):.5f}; spread {spread:.5f}")
    best = max(ETAS, key=lambda e: R[("MAJ3", e, 0.31)])
    scores["H3"] = (best in (0.20, 0.25, 0.30), f"argmax eta {best}")
    sep = {e: R[("MAJ3", e, 0.44)] / R[("MAJ3", e, 0.31)] for e in pos}
    sdev = {e: abs(sep[e] / sep[0.15] - 1) for e in pos}
    scores["H4"] = (all(v <= 1e-6 for v in sdev.values()), f"{sum(v <= 1e-6 for v in sdev.values())}/{len(pos)} within 1e-6; max {max(sdev.values()):.2e}")
    r5 = R[("MAJ5", 0.15, 0.31)] / R[("MAJ5", 0.05, 0.31)]
    scores["H5"] = (abs(R[("MAJ5", 0.0, 0.31)]) < 1e-9 and 1.6 <= r5 <= 1.85, f"MAJ5 eta0 {R[('MAJ5', 0.0, 0.31)]:.2e}; ratio {r5:.5f}")
    r112 = {e: R[("112q2", e, 0.31)] / g(e) for e in pos}
    d112 = {e: abs(r112[e] / r112[0.15] - 1) for e in pos}
    scores["H6"] = (max(d112.values()) > 0.02, f"max deviation {max(d112.values()):.5f}")
    for r in sorted(rows, key=lambda r: (r["form"], r["eps"], r["eta"])):
        print(f"{r['form']:<6} eps={r['eps']} eta={r['eta']:<5} whole={r['whole_phi']:.9f} strongest={r['strongest']}")
    for k, (ok, c) in scores.items():
        print(k, "SUPPORTED" if ok else "REFUTED", c)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if ok else "REFUTED") for k, (ok, _) in scores.items()},
            counts={k: c for k, (_, c) in scores.items()},
            maj3_over_g={str(e): ratio31[e] for e in pos}, maj3_eps_ratio={str(e): sep[e] for e in pos},
            s112_over_g={str(e): r112[e] for e in pos}, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
