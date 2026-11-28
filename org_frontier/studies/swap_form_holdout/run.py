"""Fresh holdout for whole Phi = (1 - eta)^n * W(0, eps) (see hypotheses.md, committed before this script ran).

Run from the repo root:
  python org_frontier/studies/swap_form_holdout/run.py --quick   # CI: OR3 eta 0.15 eps 0.31 vs the form, ~10 s
  python org_frontier/studies/swap_form_holdout/run.py --write   # all cases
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
HYPOTHESES_COMMIT = "e262e0ca940e59a788bc772bdfbbb204d5bce6bc"
REL = 1e-9
RULES = {"OR3": ((1, 1, 1), 1), "OR4": ((1,) * 4, 1), "OR5": ((1,) * 5, 1), "AND3": ((1, 1, 1), 3),
         "MAJ3": ((1, 1, 1), 2), "112q2": ((1, 1, 2), 2)}
P_CASES = ([("OR3", e, p) for e in (0.05, 0.15, 0.25) for p in (0.31, 0.33, 0.44)]
           + [("OR4", e, p) for e in (0.05, 0.15, 0.25) for p in (0.31, 0.33, 0.44)]
           + [("AND3", e, p) for e in (0.05, 0.15) for p in (0.31, 0.44)]
           + [("OR5", e, p) for e in (0.05, 0.15) for p in (0.31, 0.33)])
Q_CASES = [(r, e, p) for r in ("MAJ3", "112q2") for e in (0.05, 0.15) for p in (0.31, 0.44)]


def states_phi(case):
    name, eta, eps = case
    w, q = RULES[name]
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    out = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        out["".join(map(str, st))] = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
    best_state = max(out, key=lambda s: out[s])
    quiet = ("1" if name == "AND3" else "0") * (n + 1)
    return dict(form=name, n=n, eta=eta, eps=eps, whole_phi=out[best_state], strongest=best_state, quiet=quiet,
                quiet_is_strongest=bool(quiet in out and out[quiet] >= out[best_state] - REL * abs(out[best_state])),
                states={k: v for k, v in sorted(out.items())})


def close(a, b):
    return abs(a - b) <= REL * max(abs(b), 1e-12)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        rows = [states_phi(("OR3", 0.15, 0.31)), states_phi(("OR3", 0.0, 0.31))]
        a, b = rows
        print(f"OR3 eta=0.15 eps=0.31 whole={a['whole_phi']:.6f} form={(1 - 0.15) ** 3 * b['whole_phi']:.6f}")
        return
    main_cases = P_CASES + Q_CASES
    w0 = sorted({(r, 0.0, p) for r, _, p in main_cases})
    cases = sorted(set(main_cases) | set(w0), key=lambda c: (-len(RULES[c[0]][0]), c))
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(states_phi, cases, chunksize=1)
    R = {(r["form"], r["eta"], r["eps"]): r for r in rows}
    out = []
    for name, eta, eps in main_cases:
        r = R[(name, eta, eps)]
        n = r["n"]
        form = (1 - eta) ** n * R[(name, 0.0, eps)]["whole_phi"]
        out.append(dict(set="P" if (name, eta, eps) in P_CASES else "Q", form_name=name, n=n, eta=eta, eps=eps, whole=r["whole_phi"],
                        formula=form, hit=close(r["whole_phi"], form), ratio=r["whole_phi"] / form if form > 0 else None,
                        at_least=r["whole_phi"] >= form * (1 - REL), strongest=r["strongest"], quiet_is_strongest=r["quiet_is_strongest"]))
    P = [o for o in out if o["set"] == "P"]
    Q = [o for o in out if o["set"] == "Q"]
    mirror = []
    for eta in (0.05, 0.15):
        for eps in (0.31, 0.44):
            a, b = R[("AND3", eta, eps)], R[("OR3", eta, eps)]
            mirror.append(dict(eta=eta, eps=eps, and_whole=a["whole_phi"], or_whole=b["whole_phi"], equal=close(a["whole_phi"], b["whole_phi"])))
    or5 = [o for o in P if o["form_name"] == "OR5"]
    scores = {
        "H1": (all(o["hit"] for o in P), f"{sum(o['hit'] for o in P)}/{len(P)}"),
        "H2": (all(m["equal"] for m in mirror), f"{sum(m['equal'] for m in mirror)}/{len(mirror)}"),
        "H3": (all(o["quiet_is_strongest"] for o in P), f"{sum(o['quiet_is_strongest'] for o in P)}/{len(P)}"),
        "H4": (sum(o["hit"] for o in Q) >= 5 and all(o["at_least"] for o in Q if not o["hit"]),
               f"hits {sum(o['hit'] for o in Q)}/{len(Q)}, misses at least the form {sum(o['at_least'] for o in Q if not o['hit'])}/{sum(not o['hit'] for o in Q)}"),
        "H5": (all(o["hit"] for o in or5), f"{sum(o['hit'] for o in or5)}/{len(or5)}"),
    }
    for o in out:
        print(f"{o['set']} {o['form_name']:<6} eta={o['eta']} eps={o['eps']} whole={o['whole']:.9f} form={o['formula']:.9f} "
              f"{'hit' if o['hit'] else 'MISS'} ratio={'-' if o['ratio'] is None else format(o['ratio'], '.6f')} strongest={o['strongest']}")
    for m in mirror:
        print(f"mirror eta={m['eta']} eps={m['eps']} and={m['and_whole']:.9f} or={m['or_whole']:.9f} equal={m['equal']}")
    for k, (ok, c) in scores.items():
        print(k, "SUPPORTED" if ok else "REFUTED", c)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, rel_tol=REL, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if ok else "REFUTED") for k, (ok, _) in scores.items()},
            counts={k: c for k, (_, c) in scores.items()}, points=out, mirror=mirror, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
