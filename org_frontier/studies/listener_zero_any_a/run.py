"""Is one Family A listener enough to make the listeners-off score zero?

Run from the repo root: python org_frontier/studies/listener_zero_any_a/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit 9177e195). Builds on listener_zero_families.
"""
import argparse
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

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

STATE = (1, 1, 1, 1, 0, 0, 0)
CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
TABLES = {
    "NOR": (1, 0, 0, 0),
    "A_and_notPi": (0, 1, 0, 0),
    "notPi": (1, 1, 0, 0),
    "XOR": (0, 1, 1, 0),
}
A_RULES = ("NOR", "notPi", "A_and_notPi")
PHI_B = 3 * math.log2(16 / 15)
_G = {}


def listener_rule(i, name):
    t = TABLES[name]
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


def scan(names, procs):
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


def jobs():
    out = []
    for place in range(3):
        for arule in A_RULES:
            names = ["XOR", "XOR", "XOR"]
            names[place] = arule
            key = f"A_{arule}_at_E{place + 1}"
            out.append((key, tuple(names), place, arule))
    return out


def pair_ok(r, place):
    want = sorted([f"E{place + 1}", f"P{place + 1}"])
    parts = r["chosen_parts"]
    if len(parts) != 2:
        return False
    return any(list(p) == want for p in parts)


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
    cx = scan(("XOR", "XOR", "XOR"), args.procs)
    if abs(cx["chosen_raw_phi"] - PHI_B) > 1e-9:
        raise SystemExit(f"control failed: three XOR listeners-off whole φ {cx['chosen_raw_phi']}")
    print(
        f"C2 three XOR listeners, listeners-off whole φ is 0.279328213: PASS "
        f"({cx['seconds']}s parts={cx['chosen_parts']})",
        flush=True,
    )
    res = {"XOR_control": cx}
    out = Path(__file__).with_name("results")
    if args.write:
        out.mkdir(exist_ok=True)
    h1 = h2 = True
    for key, names, place, arule in jobs():
        r = scan(names, args.procs)
        r["place"] = f"E{place + 1}"
        r["a_rule"] = arule
        res[key] = r
        ok1 = abs(r["chosen_raw_phi"]) < 1e-9
        ok2 = pair_ok(r, place)
        h1 &= ok1
        h2 &= ok2
        print(
            f"{key} {'/'.join(names)} {r['seconds']}s φ={r['chosen_raw_phi']:.9f} "
            f"{'ok' if ok1 else 'MISS'} parts={r['chosen_parts']} "
            f"pair={'ok' if ok2 else 'MISS'} ties={r['n_at_min']}",
            flush=True,
        )
        if args.write:
            (out / "partial.json").write_text(json.dumps(res, indent=1) + "\n")
    scores = {"H1": h1, "H2": h2}
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        (out / "results.json").write_text(
            json.dumps(
                dict(
                    pyphi_version=version("pyphi"),
                    phi_eps=PHI_EPS,
                    hypotheses_commit="9177e19503b7bb9156b7bc07b03d0865241804c9",
                    state=list(STATE),
                    hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
                    systems=res,
                ),
                indent=1,
            )
            + "\n"
        )


if __name__ == "__main__":
    main()
