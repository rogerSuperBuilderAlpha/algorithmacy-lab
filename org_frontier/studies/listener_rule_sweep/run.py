"""Which two-input listener rules can the triangle host in the all-ones state, and what do they cost?

Run from the repo root: python org_frontier/studies/listener_rule_sweep/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md. Builds on listener_cost_derivation.
"""
import argparse
import itertools
import json
import math
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi.exceptions import StateUnreachableError  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.listener_cost_derivation import run as lcd  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))  # (Pi, A)
NAMES = {(0, 0, 0, 1): "AND", (1, 0, 0, 1): "XNOR", (0, 1, 0, 1): "copyA", (0, 0, 1, 1): "copyPi", (0, 1, 1, 1): "OR", (1, 0, 1, 1): "Pi_or_notA", (1, 1, 0, 1): "A_or_notPi"}
_orig = lcd.listener_rule
_TABLE = {}


def rule(i, name):
    if name in _TABLE:
        t = _TABLE[name]
        return lambda s: t[CELLS.index((s[i], s[3]))]
    return _orig(i, name)


lcd.listener_rule = rule


def tname(t):
    return NAMES.get(t, "t" + "".join(map(str, t)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return
    h1, reach = True, {}
    for t in itertools.product((0, 1), repeat=4):
        _TABLE[tname(t)] = t
        try:
            lcd.build((tname(t),) * 3, False)
            ok = True
        except StateUnreachableError:
            ok = False
        reach[tname(t)] = ok
        h1 &= ok == (t[3] == 1)
        print(f"{tname(t)} table={t} reachable={ok} f(1,1)={t[3]}", flush=True)
    res = {}
    h2 = h3 = True
    for t in sorted(k for k in itertools.product((0, 1), repeat=4) if k in NAMES):
        key = tname(t)
        lcd.SYSTEMS[key] = ((key,) * 3, False)
        r = lcd.scan(key, args.procs)
        res[key] = r
        m = sum(t)
        want = 3 * min(1.0, -math.log2(m / 4))
        ok2 = abs(r["chosen_raw_phi"] - want) < 1e-6
        ok3 = r["singles"] == ["E1", "E2", "E3"] and len(r["chosen_parts"]) == 4
        h2 &= ok2
        h3 &= ok3
        print(f"{key} m={m} {r['seconds']}s min normalized={r['min_normalized']:.9f} at {r['n_at_min']}; chosen raw φ={r['chosen_raw_phi']:.9f} predicted {want:.9f} {'ok' if ok2 else 'MISS'}; parts={r['chosen_parts']}", flush=True)
        if args.write:
            out = Path(__file__).with_name("results")
            out.mkdir(exist_ok=True)
            (out / "partial.json").write_text(json.dumps(dict(reachable=reach, systems=res), indent=1) + "\n")
    scores = {"H1": h1, "H2": h2, "H3": h3}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
                                                          reachable=reach, systems=res), indent=1) + "\n")


if __name__ == "__main__":
    main()
