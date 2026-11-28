"""The mirror of a vote under one-sided noise (see hypotheses.md, fixed before this script existed).

Run from the repo root:
  python org_frontier/studies/mirror_one_sided_noise/run.py --quick   # CI, ~15 s
  python org_frontier/studies/mirror_one_sided_noise/run.py --write   # full run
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
HYPOTHESES_COMMIT = "d3bee03c464dd40f8b4524d9eb214771d85951ba"
ETA = 0.2
REL = 1e-6
A_GRID = (0.1, 0.2, 0.3)
RULES = {
    "A": ((3, 1, 1, 1), 4), "A'": ((3, 1, 1, 1), 3), "B": ((2, 1, 1, 1), 4), "B'": ((2, 1, 1, 1), 2),
    "C": ((2, 2, 1, 1), 5), "C'": ((2, 2, 1, 1), 2), "D": ((1, 1, 1, 1), 4), "D'": ((1, 1, 1, 1), 1),
    "E": ((2, 2, 1, 1), 4), "E'": ((2, 2, 1, 1), 3), "G": ((2, 1, 1, 1), 3),
}
MIRROR = {"A": "A'", "B": "B'", "C": "C'", "D": "D'", "E": "E'", "G": "G"}
for _k, _v in list(MIRROR.items()):
    MIRROR[_v] = _k
# check the mirror definition once, at import
for _k, (_w, _q) in RULES.items():
    assert RULES[MIRROR[_k]] == (_w, sum(_w) - _q + 1), _k
D_STORED = {0.1: 0.999900, 0.2: 0.998403, 0.3: 0.909188}   # 1of4 under abstention, abstention_prospective/FINDINGS.md


def noise_tpm(w, q, a, mode):
    tpm = input_tpm(table_of(w, q), len(w), ETA)
    if mode == "abstain":
        tpm[:, 1:] = tpm[:, 1:] * (1 - a)
    elif mode == "yes":
        tpm[:, 1:] = tpm[:, 1:] * (1 - a) + a
    return tpm


def sweep(case):
    name, mode, a = case
    w, q = RULES[name]
    n = len(w)
    tpm = noise_tpm(w, q, a, mode)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    states = {}
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        states["".join(map(str, st))] = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
    best_state = max(states, key=lambda s: states[s])
    return dict(form=name, mode=mode, a=a, n=n, whole_phi=states[best_state], strongest=best_state, states=states)


def close(x, y, rel=REL):
    return abs(x - y) <= rel * max(abs(y), 1e-12)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        cases = [("D", "abstain", 0.1), ("D'", "yes", 0.1)]
        with Pool(2) as pool:
            rows = pool.map(sweep, cases, chunksize=1)
        for r in rows:
            print(f"{r['form']} {r['mode']} a={r['a']} whole={r['whole_phi']:.6f}")
        return
    cases = sorted({(k, m, a) for k in RULES for m in ("abstain", "yes") for a in A_GRID} | {(k, "abstain", 0.0) for k in RULES})
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    R = {(r["form"], r["mode"], r["a"]): r for r in rows}
    other = {"abstain": "yes", "yes": "abstain"}
    # H1 / H3
    h1 = []
    for k in ("A", "B", "C", "D", "E", "G"):
        m = MIRROR[k]
        for a in A_GRID:
            for mode in ("abstain", "yes"):
                x, y = R[(k, mode, a)]["whole_phi"], R[(m, other[mode], a)]["whole_phi"]
                h1.append(dict(form=k, mirror=m, a=a, mode=mode, whole=x, mirror_whole=y, ok=close(x, y)))
    h3 = [dict(a=a, abstain=R[("G", "abstain", a)]["whole_phi"], yes=R[("G", "yes", a)]["whole_phi"],
               ok=close(R[("G", "abstain", a)]["whole_phi"], R[("G", "yes", a)]["whole_phi"])) for a in A_GRID]
    # H2
    h2 = []
    for k in ("A", "B", "C", "D", "E"):
        for a in A_GRID:
            x, y = R[(k, "abstain", a)]["whole_phi"], R[(MIRROR[k], "abstain", a)]["whole_phi"]
            h2.append(dict(form=k, mirror=MIRROR[k], a=a, whole=x, mirror_whole=y, differs=not close(x, y)))
    # H4 / H5: state "S yes, every party no" = 1 0 0 0 0
    ceil = "10000"
    h4, h5 = [], {}
    for k in RULES:
        base = R[(k, "abstain", 0.0)]["states"].get(ceil)
        for a in A_GRID:
            for mode in ("yes", "abstain"):
                v = R[(k, mode, a)]["states"].get(ceil)
                if v is None or base is None:
                    continue
                same = abs(v - base) <= 1e-9
                if mode == "yes":
                    h4.append(dict(form=k, a=a, phi=v, phi0=base, same=same))
                else:
                    h5.setdefault(k, []).append(not same)
    h5_rules = [k for k, v in h5.items() if any(v)]
    # H6
    phi0 = R[("D'", "abstain", 0.0)]["whole_phi"]  # not used; AND4 = D at a = 0
    phi0 = R[("D", "abstain", 0.0)]["whole_phi"]
    h6 = [dict(a=a, ratio=R[("D", "yes", a)]["whole_phi"] / phi0, stored=D_STORED[a],
               ok=close(R[("D", "yes", a)]["whole_phi"] / phi0, D_STORED[a])) for a in A_GRID]
    for x in h1:
        print(f"H1 {x['form']}/{x['mirror']} {x['mode']} a={x['a']} {x['whole']:.9f} vs {x['mirror_whole']:.9f} {'ok' if x['ok'] else 'DIFF'}")
    for x in h2:
        print(f"H2 {x['form']} vs {x['mirror']} abstain a={x['a']} {x['whole']:.9f} vs {x['mirror_whole']:.9f} {'differs' if x['differs'] else 'same'}")
    for x in h6:
        print(f"H6 D yes a={x['a']} ratio={x['ratio']:.6f} stored={x['stored']} {'ok' if x['ok'] else 'MISS'}")
    scores = {
        "H1": all(x["ok"] for x in h1), "H2": sum(x["differs"] for x in h2) >= 10, "H3": all(x["ok"] for x in h3),
        "H4": bool(h4) and all(x["same"] for x in h4), "H5": len(h5_rules) >= 5, "H6": all(x["ok"] for x in h6)}
    counts = {"H1": f"{sum(x['ok'] for x in h1)}/{len(h1)}", "H2": f"{sum(x['differs'] for x in h2)}/{len(h2)}",
              "H3": f"{sum(x['ok'] for x in h3)}/{len(h3)}", "H4": f"{sum(x['same'] for x in h4)}/{len(h4)}",
              "H5": f"{len(h5_rules)}/{len(h5)} rules ({h5_rules})", "H6": f"{sum(x['ok'] for x in h6)}/{len(h6)}"}
    print({k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()})
    print(counts)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, rel_tol=REL, eta=ETA, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if v else "REFUTED") for k, v in scores.items()}, counts=counts,
            h1=h1, h2=h2, h3=h3, h4=h4, h5_rules=h5_rules, h6=h6, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
