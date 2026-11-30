"""XOR and the other f(1,1)=0 listener rules, scored in the listeners-off state.

Run from the repo root: python org_frontier/studies/listener_zero_sweep/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit 301ecfb7). Builds on listener_rule_sweep.
"""
import argparse
import itertools
import json
import math
import os
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.exceptions import StateUnreachableError  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

# Node order (P1, P2, P3, A, E1, E2, E3)
STATE = (1, 1, 1, 1, 0, 0, 0)
CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))  # (Pi, A)
# Non-constant rules with f(1,1) = 0
NAMES = {
    (1, 0, 0, 0): "NOR",
    (0, 1, 0, 0): "A_and_notPi",
    (1, 1, 0, 0): "notPi",
    (0, 0, 1, 0): "Pi_and_notA",
    (1, 0, 1, 0): "notA",
    (0, 1, 1, 0): "XOR",
    (1, 1, 1, 0): "NAND",
}
_TABLE = {}
_G = {}


def tname(t):
    return NAMES.get(t, "t" + "".join(map(str, t)))


def listener_rule(i, name):
    t = _TABLE[name]
    return lambda s: t[CELLS.index((s[i], s[3]))]


def build(names):
    rules, labels = lm4.system(3, "AND", "P1")
    rules = list(rules)
    for i, name in enumerate(names):
        rules[4 + i] = listener_rule(i, name)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, STATE, tuple(range(n))), labels, n


def init(names):
    sub, labels, n = build(names)
    _G.update(sub=sub, labels=labels, n=n, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    e = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    return (float(e.normalized_phi), float(e.phi))


def scan(key, procs):
    names = (key, key, key)
    sub, labels, n = build(names)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    with Pool(procs, initializer=init, initargs=(names,)) as pool:
        rows = pool.map(ev, plist, chunksize=64)
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    parts = sorted(sorted(labels[i] for i in q) for q in plist[best].parts)
    singles = sorted(q[0] for q in parts if len(q) == 1)
    return dict(
        system=key,
        rules=list(names),
        state=list(STATE),
        n=n,
        n_partitions=len(rows),
        seconds=round(time.time() - t0),
        min_normalized=mn,
        n_at_min=len(tied),
        chosen_raw_phi=rows[best][1],
        chosen_parts=parts,
        singles=singles,
    )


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
            build((tname(t),) * 3)
            ok = True
        except StateUnreachableError:
            ok = False
        reach[tname(t)] = ok
        h1 &= ok == (t[3] == 0)
        print(f"{tname(t)} table={t} reachable={ok} f(1,1)={t[3]}", flush=True)
    res = {}
    h2 = h3 = True
    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    for t in sorted(k for k in itertools.product((0, 1), repeat=4) if k in NAMES):
        key = tname(t)
        _TABLE[key] = t
        r = scan(key, args.procs)
        res[key] = r
        z = 4 - sum(t)
        want = 3 * min(1.0, -math.log2(z / 4))
        ok2 = abs(r["chosen_raw_phi"] - want) < 1e-6
        ok3 = r["singles"] == ["E1", "E2", "E3"] and len(r["chosen_parts"]) == 4
        h2 &= ok2
        h3 &= ok3
        print(
            f"{key} z={z} {r['seconds']}s min normalized={r['min_normalized']:.9f} at {r['n_at_min']}; "
            f"chosen raw φ={r['chosen_raw_phi']:.9f} predicted {want:.9f} {'ok' if ok2 else 'MISS'}; parts={r['chosen_parts']}",
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(
                json.dumps(dict(reachable=reach, systems=res), indent=1) + "\n"
            )
    scores = {"H1": h1, "H2": h2, "H3": h3}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        (out / "results.json").write_text(
            json.dumps(
                dict(
                    pyphi_version=version("pyphi"),
                    phi_eps=PHI_EPS,
                    hypotheses_commit="301ecfb7337c8013a655ea4e342ef16adbf85c28",
                    state=list(STATE),
                    hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
                    reachable=reach,
                    systems=res,
                ),
                indent=1,
            )
            + "\n"
        )


if __name__ == "__main__":
    main()
