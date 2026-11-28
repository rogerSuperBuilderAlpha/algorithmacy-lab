"""Do other three-party rules have a whole-Phi step in the flip noise eps (0.400 to 0.495)? (hypotheses.md committed before this ran)

Run from the repo root:
  python org_frontier/studies/maj3_other_rules/run.py --quick   # CI: rule R3 at eta = 0.25, eps = 0.46 and 0.465, seconds
  python org_frontier/studies/maj3_other_rules/run.py --write   # full run (240 points)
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
HYPOTHESES_COMMIT = "4c65878c329e351485d5487bf8db7099e6d4aa6d"
RULES = {"R1": ((1, 1, 1), 1), "R2": ((1, 1, 1), 3), "R3": ((2, 1, 1), 2), "R4": ((2, 1, 1), 3)}
ETAS = (0.15, 0.25, 0.30)
EPS_GRID = [round(0.400 + 0.005 * i, 3) for i in range(20)]
JUMP = 1.5
ZERO, POS = 1e-9, 1e-6


def whole(w, q, eta, eps):
    n = len(w)
    tpm = noisy_tpm(w, q, eta, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best = None
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
        best = v if best is None or v > best else best
    return best


def _w(case):
    return whole(*case)


def is_step(a, b):
    if a > ZERO and b > ZERO:
        return b / a > JUMP or b / a < 1 / JUMP
    return (a <= ZERO and b >= POS) or (b <= ZERO and a >= POS)


def steps(xs, vals):
    return [(xs[i], xs[i + 1], vals[i], vals[i + 1]) for i in range(len(xs) - 1) if is_step(vals[i], vals[i + 1])]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        w, q = RULES["R3"]
        for eps in (0.46, 0.465):
            print(f"R3 eta=0.25 eps={eps} whole={whole(w, q, 0.25, eps):.6f}")
        return
    c1, c2 = whole((1, 1, 1), 2, 0.25, 0.43), whole((1, 1, 1), 2, 0.25, 0.445)
    print(f"control MAJ3 eta=0.25: eps=0.43 {c1:.6f} (stored 0.025077); eps=0.445 {c2:.6f} (stored 0.062869)")
    if abs(c1 - 0.025077) > 1e-6 or abs(c2 - 0.062869) > 1e-6:
        raise SystemExit("PRE-REGISTERED CONTROL FAILED: stopping as written")
    cases = [(r, eta, eps) for r in RULES for eta in ETAS for eps in EPS_GRID]
    with Pool(8) as pool:
        vals = pool.map(_w, [(*RULES[r], eta, eps) for r, eta, eps in cases])
    table = {}
    for (r, eta, eps), v in zip(cases, vals):
        table.setdefault(r, {}).setdefault(str(eta), {})[str(eps)] = v
    res = dict(pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, control=dict(eps0_43=c1, eps0_445=c2), table=table)
    found = {r: {str(eta): steps(EPS_GRID, [table[r][str(eta)][str(e)] for e in EPS_GRID]) for eta in ETAS} for r in RULES}
    res["steps"] = found
    S = {}
    for h, r in (("H1", "R1"), ("H2", "R2"), ("H3", "R3"), ("H4", "R4")):
        n_steps = sum(1 for eta in ETAS if found[r][str(eta)])
        S[h] = (n_steps == 0, f"{r}: {n_steps} of 3 eta have a step" + ("" if n_steps == 0 else " at " + str({e: [(s[0], s[1]) for s in found[r][e]] for e in found[r] if found[r][e]})))
    ok5 = {r: table[r]["0.25"]["0.495"] < table[r]["0.25"]["0.4"] for r in RULES}
    S["H5"] = (all(ok5.values()), f"{ok5}")
    low = [(r, eta, eps, v) for (r, eta, eps), v in zip(cases, vals) if v <= POS]
    S["H6"] = (len(low) == 0, f"{len(low)} of {len(vals)} points at or below 1e-6" + ("" if not low else f", first {low[:3]}"))
    res["scores"] = {k: ("SUPPORTED" if v[0] else "REFUTED", v[1]) for k, v in S.items()}
    res["counts"] = {w: sum(1 for v in res["scores"].values() if v[0] == w) for w in ("SUPPORTED", "REFUTED")}
    for k, v in res["scores"].items():
        print(k, v[0], v[1])
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
