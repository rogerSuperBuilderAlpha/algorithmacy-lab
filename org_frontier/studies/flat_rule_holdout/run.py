"""Prospective holdout for the 'flat rule' classification (see hypotheses.md, committed before phase 2 ran).

Run from the repo root:
  python org_frontier/studies/flat_rule_holdout/run.py --quick     # CI: rule R4 at a = 0, two tied states (seconds)
  python org_frontier/studies/flat_rule_holdout/run.py --phase1    # a = 0 for all fresh rules (exploratory, before the commit)
  python org_frontier/studies/flat_rule_holdout/run.py --write     # phase 2: a = 0.3 under both noises; scores H1 to H5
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
HYPOTHESES_COMMIT = "332272ba2b881962230ed4e36c927f03736c23c8"
ETA = 0.2
REL = 1e-6
TIE = 1e-9
A_GRID = (0.3,)
# Five parties. 12 rules drawn at random (random.seed(20261128), random.sample) from the 67 distinct two-valued threshold functions of
# five parties (weights 1 to 4, quota 2 to sum - 1) that are not, up to relabelling of parties, one of the rules used in earlier studies.
RULES = {
    "R1": ((1, 2, 2, 4, 4), 6), "R2": ((1, 1, 1, 4, 4), 4), "R3": ((1, 1, 1, 3, 4), 4), "R4": ((1, 1, 1, 1, 3), 3),
    "R5": ((1, 2, 2, 2, 2), 6), "R6": ((1, 1, 2, 2, 4), 6), "R7": ((1, 1, 2, 2, 4), 5), "R8": ((1, 1, 2, 2, 4), 4),
    "R9": ((1, 1, 3, 3, 3), 9), "R10": ((1, 2, 2, 3, 4), 8), "R11": ((1, 2, 2, 2, 3), 7), "R12": ((1, 1, 1, 1, 4), 4),
}
QUIET, TOPS, FLOOR, ALLYES = "000000", "011111", "100000", "111111"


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
    best = max(states, key=lambda s: states[s])
    return dict(form=name, mode=mode, a=a, n=n, whole_phi=states[best], strongest=best, states=states)


def strongest_set(row):
    top = row["whole_phi"]
    return sorted(k for k, v in row["states"].items() if v >= top - TIE * abs(top))


def predict(tied):
    """The classification fitted to the 11 rules of mirror_one_sided_noise (post-hoc there)."""
    t = set(tied)
    flat_abstain = TOPS in t or {FLOOR, ALLYES} <= t
    flat_yes = FLOOR in t or {QUIET, TOPS} <= t
    return flat_abstain, flat_yes


def close(x, y):
    return abs(x - y) <= REL * max(abs(y), 1e-12)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--phase1", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        # CI: R4 at a = 0, the two states that tie for strongest (000000 and 011111), checked directly
        w, q = RULES["R4"]
        tpm = noise_tpm(w, q, 0.0, "abstain")
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(w)))
        for s in ("000000", "011111"):
            st = tuple(int(c) for c in s)
            phi = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(len(w) + 1)))).phi)
            print(f"R4 a=0.0 state={s} phi={phi:.6f}")
        return
    if args.phase1:
        with Pool(os.cpu_count() or 1) as pool:
            rows = pool.map(sweep, [(k, "abstain", 0.0) for k in RULES], chunksize=1)
        out = {}
        for r in rows:
            t = strongest_set(r)
            fa, fy = predict(t)
            out[r["form"]] = dict(rule=RULES[r["form"]], whole_a0=r["whole_phi"], tied=t, predict_flat_abstain=fa, predict_flat_yes=fy)
            print(r["form"], RULES[r["form"]], f"{r['whole_phi']:.9f}", "+".join(t), "flat_abstain", fa, "flat_yes", fy)
        (HERE / "results" / "phase1.json").write_text(json.dumps(dict(eta=ETA, rules=out, cases=rows), indent=1) + "\n")
        return
    p1 = json.loads((HERE / "results" / "phase1.json").read_text())
    cases = sorted({(k, m, a) for k in RULES for m in ("abstain", "yes") for a in A_GRID})
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(sweep, cases, chunksize=1)
    R = {(r["form"], r["mode"], r["a"]): r for r in rows}
    per_rule = {}
    for k in RULES:
        top = p1["rules"][k]["whole_a0"]
        fa = all(close(R[(k, "abstain", a)]["whole_phi"], top) for a in A_GRID)
        fy = all(close(R[(k, "yes", a)]["whole_phi"], top) for a in A_GRID)
        per_rule[k] = dict(tied=p1["rules"][k]["tied"], pred_abstain=p1["rules"][k]["predict_flat_abstain"], pred_yes=p1["rules"][k]["predict_flat_yes"],
                           flat_abstain=fa, flat_yes=fy,
                           abstain={str(a): R[(k, "abstain", a)]["whole_phi"] for a in A_GRID}, yes={str(a): R[(k, "yes", a)]["whole_phi"] for a in A_GRID})
    hits_a = sum(v["pred_abstain"] == v["flat_abstain"] for v in per_rule.values())
    hits_y = sum(v["pred_yes"] == v["flat_yes"] for v in per_rule.values())
    flat_both = [k for k, v in per_rule.items() if v["flat_abstain"] and v["flat_yes"]]
    pred_both = [k for k, v in per_rule.items() if v["pred_abstain"] and v["pred_yes"]]
    nonflat = [k for k, v in per_rule.items() if not v["pred_abstain"] and not v["pred_yes"]]
    dec = [R[(k, m, 0.3)]["whole_phi"] < p1["rules"][k]["whole_a0"] * (1 - REL) for k in nonflat for m in ("abstain", "yes")]
    zero = [k for k in RULES if p1["rules"][k]["whole_a0"] < 1e-9]
    zero_ok = [abs(R[(k, m, 0.3)]["whole_phi"]) < 1e-9 for k in zero for m in ("abstain", "yes")]
    scores = {
        "H1": (hits_a == len(RULES), f"abstain flags {hits_a}/{len(RULES)}"),
        "H2": (hits_y == len(RULES), f"forced-yes flags {hits_y}/{len(RULES)}"),
        "H3": (hits_a + hits_y >= 22, f"total flags {hits_a + hits_y}/{2 * len(RULES)} (needed 22)"),
        "H4": (sorted(flat_both) == sorted(pred_both), f"flat under both: measured {sorted(flat_both)}, predicted {sorted(pred_both)}"),
        "H5": (len(dec) > 0 and all(dec), f"predicted-neither rules {nonflat}: whole phi falls below the a = 0 value in {sum(dec)}/{len(dec)} cases"),
        "H6": (len(zero) > 0 and all(zero_ok), f"zero-phi rules {zero}: still 0 in {sum(zero_ok)}/{len(zero_ok)} cases"),
    }
    for k, v in per_rule.items():
        print(k, RULES[k], "tied", "+".join(v["tied"]), "pred", v["pred_abstain"], v["pred_yes"], "meas", v["flat_abstain"], v["flat_yes"])
    for k, (ok, c) in scores.items():
        print(k, "SUPPORTED" if ok else "REFUTED", c)
    if args.write:
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, eta=ETA, hypotheses_commit=HYPOTHESES_COMMIT,
            scores={k: ("SUPPORTED" if ok else "REFUTED") for k, (ok, _) in scores.items()},
            counts={k: c for k, (_, c) in scores.items()}, per_rule=per_rule, cases=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
